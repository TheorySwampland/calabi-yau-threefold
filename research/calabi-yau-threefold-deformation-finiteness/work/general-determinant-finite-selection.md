# Finite determinant-image selection

Date: 2026-10-25. Status: a new uniform bound of four for the determinant-map degree on the quotient, and eight on the original source, once \(H^3>8208\). The proof extends the established small-degree image argument to the actual determinant subsystem. Independent review remains pending. No bound on the source volume is obtained.

## Setting

Retain the persistent all-elliptic setup of [elliptic pencil variation](general-elliptic-pencil-variation.md). Write

\[
d=H^3,\qquad c=c_2(X)H\ge0,\qquad
s=h^0(X,H)=\frac d6+\frac c{12}.
\]

The smooth strict rank-one source has primitive ample free \(H\). The determinant subsystem and its dimension satisfy

\[
W\subset H^0(X,2H)^-,\qquad w=\dim W\ge2s-7.
\tag{1}
\]

It has no fixed divisor. Assume \(d>8208\). The [symbolic-fiber theorem](general-symbolic-fiber-bound.md#determinant-surface-image) then makes its image

\[
\Sigma\subset\mathbb P(W^*)
\]

three-dimensional.

On the smooth quotient resolution \(Z\), the same system is a subsystem of the free nef and big line bundle

\[
N=2L-B.
\]

The [anti-invariant intersection calculation](general-quasietale-deficit.md#birational-map-supplied-by-the-anti-invariant-system) gives, because every fixed curve is elliptic,

\[
N^3=2d-c=12s-2c.
\tag{2}
\]

Let

\[
a=\deg\Sigma,\qquad
r=\deg(Z\dashrightarrow\Sigma).
\]

The rational map from \(X\) has degree \(2r\), since its ratios are invariant under the symplectic deck involution and \(Z\) has the quotient function field.

## The initial degree inequality

Resolve the system on a smooth model \(p:\widehat Z\to Z\), with

\[
p^*N=M+F,
\]

where \(M\) is free and \(F\) is effective. Both \(p^*N\) and \(M\) are nef. Consequently

\[
\begin{aligned}
N^3-M^3
&=F\bigl((p^*N)^2+(p^*N)M+M^2\bigr)\ge0,\\
ra&=M^3\le12s-2c.
\end{aligned}
\tag{3}
\]

Nondegeneracy supplies \(a\ge w-3\ge2s-10\). These inequalities alone give \(r\le6\) in the present range. The actual rank-one source improves the image-degree estimate and excludes degrees five and six.

## A small-degree image forces a ruling divisor

Set

\[
\varepsilon=a-(w-3)\ge0.
\tag{4}
\]

**Lemma.** If \(s>10\), then

\[
\boxed{w\le3\varepsilon+8,\qquad 3a\ge4w-17.}
\tag{5}
\]

**Proof.** Suppose \(w>3\varepsilon+8\), and put \(R=w-3\). A general two-hyperplane section of \(\Sigma\) is an integral nondegenerate curve in \(\mathbb P^R\), of degree \(a=R+\varepsilon\). In this first Castelnuovo range its arithmetic genus is at most \(\varepsilon\).

Resolve the normalization of \(\Sigma\):

\[
\tau:T\longrightarrow\Sigma^\nu\longrightarrow\Sigma,
\qquad J=\tau^*\mathcal O_\Sigma(1).
\]

The source \(X\) dominates \(T\) generically finitely after resolving its rational map. Thus \(q(T)=0\). A general ladder

\[
T\supset S\in|J|\supset C\in|J|_S
\]

has \(S,C\) smooth. Vanishing for the free nef big \(J\) gives \(q(S)=0\). The curve \(C\) normalizes the general image curve section, including when \(\Sigma\) is nonnormal. Hence

\[
g(C)\le\varepsilon,\qquad
C_S^2=a=R+\varepsilon>4\varepsilon+5.
\tag{6}
\]

This is precisely the normalization and high-self-intersection argument established in [small-degree image selection](general-small-degree-image.md#normalization-and-sectional-genus). Its geometric input is [Hartshorne, Theorem 4.1](https://www.numdam.org/item/PMIHES_1969__36__111_0.pdf#page=13): such a curve becomes a section of a geometrically ruled surface after a birational modification away from it. The ruled base has genus \(g(C)=q(S)=0\). Therefore \(C\simeq\mathbb P^1\).

Restriction in the ladder is surjective because both irregularities vanish. It follows that

\[
h^0(T,J)=2+h^0(C,J|_C)=a+3.
\tag{7}
\]

On the finite normalization \(\Sigma^\nu\), the corresponding ample line bundle \(A\) has the same sections. Its complete morphism is finite and birational, because it includes the original embedding coordinates. The image has degree \(a\) in \(\mathbb P^{a+2}\), hence has minimal degree and is normal. Thus this complete morphism identifies \(\Sigma^\nu\) with that minimal-degree threefold.

Since \(a\ge2s-10>10\), the linear-space, quadric and Veronese-cone cases are excluded. The minimal-degree classification therefore gives a rational normal scroll, possibly a cone, with a dense ruling by planes.

Choose a general ruling plane \(\Pi\). Its inverse image under the rational map from \(X\) has a nonzero effective divisorial closure \(D\subset X\). The hyperplanes of \(\mathbb P^{a+2}\) containing \(\Pi\) form a vector space of dimension \(a\).

Every section of \(A\) pulls back to a section of \(2H\): on the complement of the codimension-two base locus of \(W\), the map lifts to the finite normalization and identifies the pulled-back line bundle with \(2H\); sections then extend on smooth \(X\). Dominance preserves linear independence. The selected \(a\)-dimensional subspace therefore gives

\[
a\le h^0(X,2H-D).
\tag{8}
\]

Write \(D\equiv kH\), where \(k\) is a positive integer. For \(k=1\), Kodaira vanishing and Riemann–Roch give \(h^0(2H-D)=s\), allowing a numerically trivial twist. For \(k=2\), that dimension is at most one; for \(k>2\), it is zero. Hence (8) implies \(a\le s\). This contradicts \(a\ge2s-10>s\).

Thus \(w\le3\varepsilon+8\). Substituting (4) gives the second inequality in (5). \(\square\)

The change from the earlier complete-primitive-image argument is explicit: completeness of \(W\) is not used. Its normalized image can acquire additional sections, and those sections still pull back into \(H^0(X,2H)\). The ruling divisor bounds their relevant subspace by \(s\).

## Uniform finite degree

Combining (1), (3), and (5) gives

\[
3a\ge4w-17\ge8s-45,
\]

and consequently

\[
\boxed{(8r-36)s+6c\le45r.}
\tag{9}
\]

If \(r\ge5\), then

\[
s\le\frac{45r}{8r-36}\le\frac{225}{4}.
\]

Since \(s\) is integral, \(s\le56\), and therefore \(d=6s-c/2\le336\). This contradicts \(d>8208\).

The actual remaining map thus satisfies

\[
\boxed{
\deg(Z\dashrightarrow\Sigma)\le4,\qquad
\deg(X\dashrightarrow\Sigma)\le8.
}
\tag{10}
\]

Equivalently, the large-volume determinant map selects an actual subfield of the quotient function field of index at most four. This is a degree bound for the given map, not a claim that it is birational or a Galois quotient.

## Remaining requirement

The finite determinant image is now confined to four possible quotient degrees. Neither the image degree \(a\), its sectional genus, its base scheme, nor the source volume is bounded by (9) when \(r\le4\).

The full anti-invariant system remains birational on \(Z\), but the determinant system is a subsystem; that birationality does not transfer to \(W\). Even if its rational map has degree two, obtaining a useful involution does not establish divisorial branch positivity.

The ruling exclusion above uses actual divisors on the original rank-one source. No smoothing transition, preservation of source ancestry, smoothness of the determinant image, or finiteness of its special scheme fibers is assumed.

Continuation (2026-10-27): the [corrected quotient Serre bundle](general-finite-image-volume-selection.md) realizes the determinant system on the smooth quotient resolution, with a reduced nodal zero curve and a branch correction growing linearly with volume. The [finite-branch analysis](general-finite-branch-volume.md) shows that a bounded-degree finite ramified morphism would bound volume, but this specified determinant map has no regularization on a birational terminal Calabi–Yau model of the rank-one source. Its base scheme and graph discrepancy remain essential.
