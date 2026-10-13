# Exclusion of the higher-degree excess-two small contraction

Date: 2026-10-14.

Status: complete derived argument under the stated excess-two contraction hypotheses, pending independent review. The joining-line calculation was developed jointly with the projective-bundle branch. It avoids any assumption that the exceptional locus is normal and does not use classification of its fibers or a theorem on varieties of minimal rational tangents.

## Statement

Let \(Y\) be a smooth complex Fano \(n\)-fold with \(\operatorname{Pic}(Y)=\mathbf Z[M]\), where \(M\) is ample. Let \(E\) be an ample vector bundle satisfying

\[
r=\operatorname{rk}E=n-3,\qquad n\ge11,\qquad \det E=-K_Y=iM.
\]

Let \(\mathcal H\) be an irreducible unsplit covering family of minimal free rational curves of anticanonical degree

\[
\ell=r+2=n-1.
\]

Write \(d=M\cdot C\) for a member of this family, so \(id=\ell\), and assume \(d>1\). On \(Z=\mathbf P_Y(E)\), in the quotient convention, write \(\xi=c_1(\mathcal O_Z(1))\). Assume that

\[
D=d\xi-\pi^*M
\]

is semiample and supports the second extremal contraction \(\varphi:Z\to T\), and that its ray has length \(r\). Thus \(-K_Z=r\xi\), and the minimal lifts of \(\mathcal H\) are contracted by \(\varphi\).

**Then \(\varphi\) is not a small contraction.**

The proof uses the [maximal-fiber section lemma](ample-bundle-maximal-fiber-section.md): under the preceding hypotheses, a fiber component of dimension \(n\) forces \(d=1\). Consequently every fiber component here has dimension at most \(n-1\).

## Joining-line lemma

The following observation applies more generally to a birational contraction supported by a semiample divisor \(D=d\xi-\pi^*M\) on a projective bundle over a smooth \(n\)-fold. Its restriction to every \(\pi\)-fiber is ample, so \(\pi\) is finite on every \(\varphi\)-fiber.

Let \(F_1,F_2\) be irreducible components of fibers over distinct points of \(T\), of dimensions \(f_1,f_2\). Suppose

\[
f_1+f_2>n.
\]

For any pair \((z_1,z_2)\in F_1\times_YF_2\), the projective line joining \(z_1\) to \(z_2\) in their common \(\pi\)-fiber is contained in the exceptional locus of \(\varphi\).

Choose an irreducible reduced component \(W\) of \(F_1\times_YF_2\) containing the pair. The diagonal of the smooth variety \(Y\) has codimension \(n\), so the dimension inequality gives

\[
\dim W\ge f_1+f_2-n\ge1.
\]

Write \(q:W\to Y\) for the common projection, \(L_j\) for the pullback of \(\mathcal O_Z(1)\) from \(F_j\), and \(h=c_1(q^*M)\). The two points lie over distinct \(\varphi\)-values and are therefore distinct everywhere on \(W\). The two quotient maps give a surjection

\[
q^*E\twoheadrightarrow L_1\oplus L_2.
\]

Its projectivization

\[
S=\mathbf P_W(L_1\oplus L_2)\longrightarrow Z
\]

is the family of joining lines. Put \(\eta=c_1(\mathcal O_S(1))\).

Some positive multiple of \(D\) is pulled back from an ample line bundle on \(T\). Hence its restriction to each \(F_j\) is trivial, and

\[
c_1(L_1)=c_1(L_2)=\frac hd
\]

as rational divisor classes on \(W\). The projective-bundle relation therefore gives

\[
\left(\eta-\frac hd\right)^2=0,
\qquad
(D|_S)^2=(d\eta-h)^2=0.
\]

This is an identity of intersection operators, so it is valid even when \(W\) is singular. Since \(D|_S\) is semiample, the equality implies \(\dim\varphi(S)\le1\): an image of dimension at least two would give a positive intersection of two pullbacks of ample divisors with enough ample divisors on \(S\). Its degree on each joining line is \(d>0\), so the image has dimension exactly one.

The map \(S\to Z\) is finite onto its image. Indeed, \(W\to Y\) is finite, and over a fixed point of \(Y\) the map is the union of finitely many embedded projective lines. Thus its irreducible image \(N\) has dimension

\[
\dim N=\dim W+1\ge2.
\]

Because \(\varphi(N)\) is a curve, a dense open subset of \(N\) lies in positive-dimensional \(\varphi\)-fibers. The exceptional locus is closed, so \(N\) is contained in it. This proves the lemma.

## Generic linearity

Let \(A\) be an irreducible exceptional component dominating \(Y\), and let \(f\) be the dimension of a general fiber of \(A\to\varphi(A)\). Suppose \(2f>n\).

Take two general points \(z_1,z_2\) of a general fiber \(A_y\), allowing them to lie on different irreducible components of that fiber. They lie in the locus where the relevant \(\varphi\)-fiber components have dimension \(f\), and outside all other irreducible exceptional components. Moreover \(\varphi(z_1)\ne\varphi(z_2)\) for a general pair, because \(\varphi\) is finite on the \(\pi\)-fiber. The joining-line lemma applies.

Its irreducible image \(N\) lies in the exceptional locus and contains \(z_1\), which lies on \(A\) alone. Thus \(N\subset A\), and the line joining \(z_1,z_2\) lies in \(A_y\). By closure, a general fiber is closed under joining any two of its points. A projective subset with this property is a single linear subspace. The geometric generic fiber is reduced in characteristic zero, so it is a linear projective space also as a reduced scheme.

This conclusion requires neither normality of \(A\) nor equidimensionality of \(A\to Y\).

## The component swept by minimal lifts

Assume for contradiction that \(\varphi\) is small. The positive splitting types of \(E\) along a general member of \(\mathcal H\) are

\[
\mathcal O(3)\oplus\mathcal O(1)^{\oplus(r-1)}
\quad\text{or}\quad
\mathcal O(2)^{\oplus2}\oplus\mathcal O(1)^{\oplus(r-2)}.
\]

The first type is impossible generically: its minimal quotients sweep a \(\mathbf P^{r-2}\) in every general \(\pi\)-fiber, and hence a divisor in \(Z\), whereas a small contraction has no exceptional divisor. Thus the general type is the second one.

Over a dense open subset of the irreducible family \(\mathcal H\), the parameters of its minimal lifts form an irreducible \(\mathbf P^{r-3}\)-bundle. The closure of their locus is irreducible and dominates \(Y\); denote it by \(A\). Its generic \(\pi\)-fiber has dimension at least \(r-3\), so

\[
\dim A\ge n+r-3=2n-6.
\]

Since \(\dim Z=2n-4\) and the contraction is small, equality holds and \(A\) is an exceptional component of codimension two. Put

\[
k=r-3=n-6.
\]

The fiber-locus inequality gives, for the general \(\varphi\)-fiber on \(A\),

\[
f\ge\dim Z+r-1-\dim A=n-2.
\]

In particular \(2f>n\). The joining-line lemma therefore makes the geometric generic \(\pi\)-fiber of \(A\) a single linear \(\mathbf P^k\).

## Quotient away from codimension two

The generic plane defines a rational section of the relative Grassmannian of rank-\(k+1\) quotients of \(E\). The Grassmannian is proper over \(Y\). Because \(Y\) is smooth, the section extends over every codimension-one point by the valuative criterion. It is consequently a morphism on an open set

\[
U\subset Y,\qquad \operatorname{codim}(Y\setminus U)\ge2.
\]

It gives a locally free quotient \(E|_U\twoheadrightarrow Q\) of rank \(k+1=r-2\). The associated \(\mathbf P_U(Q)\) and \(A|_U\) are integral closed subvarieties with the same generic fiber, so

\[
A|_U=\mathbf P_U(Q).
\]

A general free member \(f:\mathbf P^1\to Y\) of \(\mathcal H\) avoids \(Y\setminus U\). This is the usual avoidance property for general free curves and a fixed subset of codimension at least two; the evaluation map is smooth along the free locus, so the incidence with that subset has too small a dimension to meet a general member.

Along this curve the minimal-quotient plane is the fiber of \(\mathbf P(f^*Q)\). Equivalently, the kernel of \(f^*E\twoheadrightarrow f^*Q\) and the canonical \(\mathcal O(2)^{\oplus2}\) summand are saturated subbundles with the same generic fiber. Hence

\[
f^*Q=\mathcal O(1)^{\oplus(r-2)},\qquad
\mathbf P(f^*Q)=\mathbf P^1\times\mathbf P^k.
\]

The contraction \(\varphi\) is constant on every \(\mathbf P^1\)-factor, since those factors are minimal lifts.

## Rational-map contradiction

Put \(B=\varphi(A)\). The maximal-fiber section lemma and \(d>1\) give \(f\le n-1\). Therefore

\[
\dim B=\dim A-f\ge n-5=k+1.
\]

On the other hand, \(\varphi\) is finite on each \(A_y\), so the cycle \(\varphi_*[A_y]\) has dimension \(k\). After restricting to a dense open set, this family of cycles defines the rational Chow map

\[
g:Y\dashrightarrow\operatorname{Chow}_k(B),\qquad
y\longmapsto\varphi_*[A_y].
\]

The map is nonconstant: if the image cycle were constant, the dense union of the sets \(\varphi(A_y)\) would have dimension \(k\), contradicting \(\dim B\ge k+1\).

But \(g\) is constant along a general member of \(\mathcal H\). Indeed, on \(\mathbf P^1\times\mathbf P^k\) the map \(\varphi\) factors through \(\mathbf P^k\); both its image cycle and its mapping multiplicity are independent of the point of \(\mathbf P^1\).

Embed the projective closure of \(g(Y)\) in projective space. The corresponding rational map is represented by a linear system on a line bundle \(L\), after removing its common divisorial factor. Its base locus has codimension at least two. Since \(g\) is nonconstant and \(\operatorname{Pic}(Y)=\mathbf Z[M]\),

\[
L=aM\qquad\text{for an integer }a>0.
\]

Choose the general free curve above also to avoid this base locus. Constancy of \(g\) on it gives

\[
0=\deg f^*L=a\,d>0,
\]

a contradiction. Thus \(\varphi\) cannot be small.

## Divisorial corollary

The same joining-line lemma has a separate consequence for a dominant exceptional divisor \(A\). The fiber-locus inequality gives \(f\ge r=n-3\). For \(n\ge11\), one has \(2f>n\). Hence its geometric generic \(\pi\)-fiber is a linear hyperplane \(\mathbf P^{r-2}\).

Equivalently, the coefficient of \(\xi\) in the divisor class of \(A\) is one. This conclusion does not require a classification of general \(\varphi\)-fibers. Further analysis of that divisorial branch is separate from the present small-contraction proof.

## Relation to earlier route

The [earlier linear-locus descent note](excess-two-linear-locus-descent.md) isolates a valid obstruction to descent from dimension counts alone: several generic planes can have a branched component cover. The new joining-line identity eliminates that configuration using the contraction itself. It also makes global descent unnecessary: the quotient on the complement of codimension two suffices for the rational-map contradiction.
