# Rank-one determinant Noether–Lefschetz gap

## Status

New exploration result, 2026-10-16; pending human or separately commissioned review. In each of the five remaining rank-one numerical branches, the full determinant-surface family is confined to the Noether–Lefschetz locus. The determinant differential is computed exactly below, and the canonical subfamily is identified with ramification of finite linear projections. These statements close the proposed dominance route; they do not bound the degree.

## Setting

Retain the primitive Picard-rank-one setting of [Rank-one normal Segre endpoint](rank-one-normal-segre-endpoint.md). Thus \(X\subset\mathbf P^N\) is a smooth simply connected strict Calabi–Yau threefold, the embedding is nondegenerate and linearly normal, and

$$
\operatorname{Pic}(X)=\mathbf Z[H],\qquad
d=H^3,\qquad
v=h^0(X,H)=N+1,\qquad b=N-3=v-4.
$$

Write

$$
m=\frac{c_2(X)H}{d},\qquad
n=\frac{e(X)}{2d},\qquad
G=N_{X/\mathbf P^N}(-H).
$$

The five branches under consideration are

$$
(m,n)=(1,-1),(1,-2),(2,-1),(2,-2),(2,-3).
\tag{1}
$$

The accepted endpoint calculation gives global generation of \(G\), \(\det G=\mathcal O_X(4H)\), and, for general \(b\) sections, an exact sequence

$$
0\longrightarrow V\otimes\mathcal O_X
\longrightarrow G
\longrightarrow i_*L
\longrightarrow0,
\qquad \dim V=b,
\tag{2}
$$

where \(i:D\hookrightarrow X\) is a smooth divisor in \(|4H|\). Put \(h=H|_D\) and

$$
A=\mathcal O_D(4h)\otimes L^{-1}.
$$

Both \(A\) and \(L\) are globally generated, and

$$
h^2=4d,\qquad
c_1(L)h=(m+6)d,\qquad
c_1(L)^2=(4+2m-2n)d.
\tag{3}
$$

## Non-dominance theorem

In every case of (1), the rational determinant map

$$
\delta:\operatorname{Gr}\bigl(b,H^0(X,G)\bigr)
\dashrightarrow |4H|
\tag{4}
$$

is non-dominant.

Indeed, the intersection determinant of \(h\) and \(c_1(L)\) is

$$
4d\cdot c_1(L)^2-\bigl(c_1(L)h\bigr)^2
=-\bigl(m^2+4m+20+8n\bigr)d^2.
\tag{5}
$$

The positive coefficient on the right, before the minus sign, is respectively

$$
17,\ 9,\ 24,\ 16,\ 8.
$$

Thus \(c_1(L)\) is not even a rational multiple of \(h\). Every smooth surface obtained from (2) has Picard rank at least two.

On the other hand, a very general member of \(|4H|\) has Picard group \(\mathbf Z[h]\). Apply [Scott Nollet, *Noether–Lefschetz theory and questions of Srinivas*, Theorem 1.13, p. 5](https://faculty.tcu.edu/snollet/I-70.pdf), with the two very ample line bundles both equal to \(\mathcal O_X(2H)\); its remaining hypothesis is \(H^0(X,K_X+4H)\ne0\). This is also an instance of Moishezon's theorem, stated there as Theorem 1.11.

If (4) were dominant, the image of its open set parametrizing smooth determinant surfaces would contain a nonempty Zariski open subset of \(|4H|\). Such an open contains a very general surface, contradicting (5). This proves non-dominance for the full space of global sections, rather than only for a chosen generating subspace.

## Determinant differential

Dualizing (2) gives

$$
0\longrightarrow G^*
\longrightarrow V^*\otimes\mathcal O_X
\longrightarrow i_*A
\longrightarrow0.
\tag{6}
$$

Nondegeneracy gives \(H^0(X,G^*)=0\), so the image

$$
V_A=\operatorname{im}\bigl(V^*\longrightarrow H^0(D,A)\bigr)
\tag{7}
$$

has dimension \(b\). Also \(H^1(X,\mathcal O_X)=0\), so

$$
H^0(X,G)\longrightarrow H^0(D,L)
$$

is surjective. The same vanishing identifies

$$
T_{[D]}|4H|
\simeq H^0(D,\mathcal O_D(4h))
=H^0(D,K_D).
\tag{8}
$$

At the point \(V\) of the Grassmannian, the differential has exactly the image

$$
\boxed{
\operatorname{im}(d\delta_V)
=\operatorname{im}\left[
V_A\otimes H^0(D,L)
\longrightarrow H^0(D,K_D)
\right].
}
\tag{9}
$$

To check (9), restrict the section matrix to \(D\). Its kernel is \(A^{-1}\) and its cokernel is \(L\). An infinitesimal variation of the matrix induces a map

$$
A^{-1}\longrightarrow L,
$$

which is the derivative of its determinant along \(D\). In a local normal form \(\operatorname{diag}(1,\ldots,1,z)\), this is the usual adjugate formula. The components of the kernel inclusion are the \(b\) sections in \(V_A\), and each varying column can have an arbitrary image in \(H^0(D,L)\). Variations from changing the basis of \(V\) contribute only a scalar multiple of the original determinant, which vanishes in the target (8). This proves the asserted equality after passing to the Grassmannian.

Consequently, in each branch (1), multiplication in (9) fails to be surjective at every smooth determinant point. Surjectivity at one such point would make (4) dominant. At a general determinant point its cokernel dimension is the codimension of the image of (4).

This is a necessary failure of multiplication on an actual surface. The calculation supplies no estimate forcing that cokernel to vanish when \(d\) grows.

## Ramification interpretation

Let \(S=H^0(X,H)\). The first-jet sequence of the embedding is

$$
0\longrightarrow G^*
\longrightarrow S\otimes\mathcal O_X
\longrightarrow J^1(H)
\longrightarrow0.
\tag{10}
$$

Choose a general \(b\)-dimensional subspace \(V\subset S^*\). Its annihilator \(W=V^\perp\subset S\) has dimension four and defines a finite morphism

$$
f:X\longrightarrow\mathbf P(W^*)\simeq\mathbf P^3.
$$

Here generality makes \(W\) basepoint free, and \(f^*\mathcal O_{\mathbf P^3}(1)=H\) makes \(f\) finite. The determinant divisor of \(V\otimes\mathcal O_X\to G\) is also the determinant divisor of

$$
W\otimes\mathcal O_X\longrightarrow J^1(H).
$$

By the principal-parts and Euler sequences, this is the ramification divisor of \(f\). Comparing (6) with (10) also gives the exact identification

$$
i_*A\simeq\Omega_{X/\mathbf P^3}\otimes\mathcal O_X(H).
\tag{11}
$$

Thus the extra line bundle has a concrete source: relative differentials of a finite projection. Equation (11) provides no extension of \(A\) to a line bundle on \(X\). In particular, the transverse description at a fold does not give such an extension across the cusp locus.

This canonical family is parametrized by \(\operatorname{Gr}(b,S^*)\), of dimension \(4b=4v-16\). Riemann–Roch gives

$$
\dim |4H|=\frac{32+m}{3}d-1
=
\begin{cases}
44v-1,&m=1,\quad d=4v,\\
34v-1,&m=2,\quad d=3v.
\end{cases}
$$

Its image therefore has codimension at least \(40v+15\) for \(m=1\), and at least \(30v+15\) for \(m=2\). Even before using (5), this projection family is far too small to dominate \(|4H|\).

## Remaining requirement

The accepted vanishings \(H^0(D,A-h)=H^1(D,A-h)=0\) remain valid, but neither these nor the multiplication failure (9) gives a degree bound. A continuation would need a new restriction on these special determinant surfaces, or a quantitative estimate on the relevant multiplication map and its Noether–Lefschetz locus. Dominance of the determinant family itself is excluded by the theorem above.
