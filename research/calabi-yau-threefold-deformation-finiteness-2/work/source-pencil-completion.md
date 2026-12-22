# Extension rigidity in the source pencil case

Date: 2026-10-28. Status: exploratory deduction, awaiting independent review. This note uses the actual ideal-kernel setting and the local construction in [source-point-object.md](source-point-object.md). It does not establish boundedness of all smooth source completions.

## Result

Let \(x\in\Sigma\setminus F\) be an actual noncommon nonflat source point. Assume its full divisorial fiber \(S\subset Y\) is integral and its residual curve is empty. Write its transformed point sheaf as

\[
0\longrightarrow T\longrightarrow M\longrightarrow Q\longrightarrow0,
\qquad
Q=\mathcal O_Y(-S),
\qquad
T=\mathcal O_S(-A).
\tag{Q1}
\]

Here \(A\) is any nonzero first-order tangent limit from the preceding note. It is an effective Cartier curve on \(S\), with

\[
P_A(n)=dn-b,\qquad d\le K,
\qquad
\lambda=K_S+A\text{ nef},\qquad 1\le b\le49.
\tag{Q2}
\]

The notation \(K_S+A\) means the corresponding line bundle; an integral Cartier divisor in the smooth \(Y\) is Gorenstein, so it is defined even when \(S\) is singular.

**Theorem A.** The actual extension space satisfies

\[
\boxed{\qquad
1\le r:=\dim\operatorname{Ext}^1_Y(Q,T)
=h^1(Y,I_A(S))\le2.
\qquad}
\tag{Q3}
\]

If \(r=2\), there is an integral rational curve \(\Gamma\subset\Sigma\) through \(x\) that is a component of every original curve \(C_y\) for general \(y\in S\). Consequently \(S\) lies generically in the reducible-curve boundary. If the general original curve over \(S\) is integral, then \(r=1\), and (Q1) is the unique nonsplit extension for its fixed \((T,Q)\), up to isomorphism.

**Theorem B.** Suppose additionally that \(S\) is smooth and the tangent system has no base point and has one-dimensional image. Factor its morphism through a connected-fiber morphism

\[
f:S\longrightarrow B,
\qquad \mathcal O_S(A)=f^*L,
\qquad m=\deg L>0.
\tag{Q4}
\]

If \(g\) is the genus of a general fiber, then

\[
m(g-1)=b,
\qquad
b\le\chi(\mathcal O_S)\le b+m\le2b,
\qquad g(B)\le m+1.
\tag{Q5}
\]

In particular, this actual smooth pencil sector has the uniform intrinsic budgets

\[
\boxed{\qquad
-4b\le S^3\le18b,
\qquad
-12b\le c_2(Y)S\le32b.
\qquad}
\tag{Q6}
\]

These bounds do not bound the degree \(H^2S\) in the original parameter polarization. The remaining distinction is between a bounded intrinsic intersection budget and bounded embedding data in the fixed family of \(Y\)'s.

## The extension space lies inside the actual nonflat locus

The point sheaf \(M\) is simple, and (Q1) is its intrinsic torsion sequence. The torsion-free quotient and torsion subsheaf are therefore preserved by every isomorphism between two such middle terms. Since \(S\) is integral and projective,

\[
\operatorname{Aut}(T)=\mathbf C^*,\qquad
\operatorname{Aut}(Q)=\mathbf C^*.
\tag{Q7}
\]

Also \(\operatorname{Hom}(Q,T)=0\): a nonzero map would give a nonzero square-zero endomorphism of \(M\), contrary to simplicity. The extension is nonsplit, for a split middle term is not simple. Thus \(r\ge1\).

Nonzero extension classes, modulo these two scalar automorphism groups, are parametrized by

\[
\mathbf P\operatorname{Ext}^1_Y(Q,T)\simeq\mathbf P^{r-1}.
\tag{Q8}
\]

Different points give nonisomorphic sheaves. Indeed, any isomorphism preserves their intrinsic torsion sequences and hence identifies their extension classes up to a scalar. Every nonzero middle term is simple as well: an endomorphism induces scalars on \(T\) and \(Q\); compatibility with a nonzero extension makes the scalars equal, and the remaining possible off-diagonal term is ruled out by \(\operatorname{Hom}(Q,T)=0\).

Take the universal extension locally near the point representing \(M\), and apply the fixed inverse Fourier–Mukai equivalence. This is a family of perfect complexes on \(X\). At the given parameter it is \(\mathcal O_x\). Being a flat family of sheaves concentrated in degree zero, with zero-dimensional support and length one, is open near that parameter. The inverse family consequently consists of skyscraper sheaves on a nonempty open subset \(W\subset\mathbf P^{r-1}\). A base line-bundle factor does not affect the associated map

\[
W\longrightarrow X.
\tag{Q9}
\]

This is the same actual point-object deformation principle used in the pinned [source-presentation theorem][source]; here it is applied to a finite-dimensional family of extensions rather than to arbitrary complexes. The map (Q9) is injective on geometric points, by the preceding extension classification and full faithfulness. It is therefore quasi-finite onto its image.

Every middle sheaf over \(W\) has nonzero torsion supported on \(S\). Consequently all corresponding source points lie in \(\Sigma\setminus F\). The inherited theorem gives \(\dim\Sigma\le1\), and hence

\[
r-1=\dim W\le1.
\tag{Q10}
\]

This proves the upper bound in (Q3). It uses the dimension of the actual nonflat locus, which is stronger here than the abstract tangent bound \(\dim\operatorname{Ext}^1(M,M)=3\).

If \(r=2\), the image of \(W\), an open subset of \(\mathbf P^1\), has an integral rational closure \(\Gamma\subset\Sigma\). For every \(y\in S\), all points of that image belong to the original curve \(C_y\), because \(S\) remains the divisorial support of their transposed fibers. Closedness gives \(\Gamma\subset C_y\). Thus it is an irreducible component whenever \(C_y\) is reduced. If the general curve over \(S\) were integral, all those curves would equal \(\Gamma\), contradicting the distinctness of the original point-family members. This proves the geometric conclusion of Theorem A.

The argument also works with a nonempty residual curve provided \(T\) remains simple and the torsion-free quotient \(I_C(-S)\) is fixed: the full extension space then still has dimension at most two. In that case the equality with \(h^1(I_A(S))\) is replaced by the corresponding full Ext group; local Ext contributions must be retained.

## Cohomology in the pencil case

The preceding note proved

\[
H^0(S,\mathcal O_S(S-A))=0,
\qquad
H^1(S,\mathcal O_S(S-A))\ne0.
\tag{Q11}
\]

Together with

\[
0\to\mathcal O_Y\to I_A(S)
\to\mathcal O_S(S-A)\to0
\tag{Q12}
\]

and \(H^1(\mathcal O_Y)=H^2(\mathcal O_Y)=0\), this identifies the extension group in (Q3). If \(S\) is smooth, surface Serre duality gives

\[
h^2(S,\mathcal O_S(A))=0,
\qquad
h^1(S,\mathcal O_S(A))=r\in\{1,2\}.
\tag{Q13}
\]

These cohomology restrictions come from actual simplicity and the complete point family. They do not follow from the arithmetic genus of \(A\) alone.

Assume now (Q4). Its base is a smooth projective curve after Stein factorization, and \(f_*\mathcal O_S=\mathcal O_B\). Thus

\[
s:=h^0(S,\mathcal O_S(A))=h^0(B,L),
\qquad 2\le s\le m+1.
\tag{Q14}
\]

The lower bound follows from the positive-dimensional tangent image. The upper bound is the elementary degree bound for sections of a line bundle on a curve, proved by successively evaluating at \(m+1\) distinct points.

Numerically \(A=mF\), where \(F\) is a smooth general fiber of \(f\). Hence \(A^2=0\) and adjunction gives \(K_SA=2m(g-1)\). On the other hand, the actual flat-limit polynomial gives \(p_a(A)=b+1\), so

\[
K_SA=2b,
\qquad m(g-1)=b.
\tag{Q15}
\]

Therefore \(g\ge2\), \(m\mid b\), \(m\le b\), and \(g\le b+1\). Surface Riemann–Roch and (Q13) yield the exact identity

\[
\boxed{\qquad \chi(\mathcal O_S)=b+s-r.\qquad}
\tag{Q16}
\]

Using (Q14) and \(1\le r\le2\) proves the Euler-characteristic interval in (Q5). If general \(C_y\) over \(S\) is integral, then \(r=1\) and the lower bound improves to \(\chi(\mathcal O_S)\ge b+1\).

The Leray spectral sequence gives an injection \(H^1(B,L)\hookrightarrow H^1(S,\mathcal O_S(A))\). Thus \(h^1(B,L)\le2\). Riemann–Roch on \(B\), with \(s\ge2\), gives

\[
g(B)=m+1-s+h^1(B,L)\le m+1,
\tag{Q17}
\]

which is the final assertion of (Q5). No semipositivity theorem for the fibration is needed for these estimates.

## Cubic and Chern budget

Since \(\lambda=K_S+A\) is nef and \(A^2=0\),

\[
0\le\lambda^2=K_S^2+4b.
\tag{Q18}
\]

This gives \(K_S^2\ge-4b\). For a smooth projective surface with \(\chi(\mathcal O_S)>0\), the usual minimal-surface inequality gives

\[
K_S^2\le9\chi(\mathcal O_S).
\tag{Q19}
\]

For nonnegative Kodaira dimension, contract the \((-1)\)-curves and use the Miyaoka–Yau inequality on the smooth minimal model; each blowup decreases \(K^2\) and preserves \(\chi\). A primary formulation covering nef canonical classes is [Liu, Theorem 1.1][my]. If \(S\) is ruled, positivity of \(\chi\) forces it to be rational; the minimal models are \(\mathbf P^2\) or ruled rational surfaces, with \(K^2\le9\). This also gives (Q19). Here (Q16) already proves \(\chi>0\).

Adjunction in the Calabi–Yau threefold gives \(K_S^2=S^3\). Combining (Q18), (Q19), and \(\chi\le2b\) gives the cubic interval in (Q6). The divisor Riemann–Roch identity is

\[
c_2(Y)S=12\chi(\mathcal O_S)-2S^3.
\tag{Q20}
\]

Its upper bound follows from \(\chi\le2b\) and \(S^3\ge-4b\). For the lower bound, keep the correlation \(S^3\le9\chi\), obtaining \(c_2(Y)S\ge-6\chi\ge-12b\). This proves all of (Q6).

At \(b\le49\), one may record the numerical bounds

\[
-196\le S^3\le882,
\qquad -588\le c_2(Y)S\le1568.
\tag{Q21}
\]

Their purpose is to rule out unrestricted intrinsic surface-complexity growth in this actual smooth free-pencil branch, not to treat them as an ample-degree bound.

## The unresolved embedding mechanism

The Hodge-index proof in the preceding note bounds \(H^2S\) when the tangent system has two-dimensional image because its moving divisor has positive square. In the present case \(A^2=0\), even though \(K_SA=2b\) is fixed. Equations (Q3) and (Q6) do not change that zero into a positive intersection. There is still no bound for \(H^2S\), nor for the slope of the surface class relative to the fixed \(H\).

If the tangent pencil has fixed components or base points, the identity becomes

\[
\chi(\mathcal O_S)=b+h^0(S,\mathcal O_S(A))-r-A^2,
\tag{Q22}
\]

for smooth \(S\). A negative fixed-part self-intersection can therefore absorb Euler-characteristic growth. Replacing \(A\) by its moving part without retaining this correction would lose actual data. Nonintegral surfaces, singular surfaces without a suitable discrepancy control, and nonempty residual curves also remain outside Theorem B.

The surviving actual obstruction is now constrained: its extension cohomology is one- or two-dimensional; the two-dimensional case supplies a rational fixed source component in the reducible boundary; and a smooth free pencil has the bounded intrinsic data (Q5)–(Q6). A completion theorem still needs control of the embedding of these surfaces in the original bounded parameter family, or a uniform change of parameter model that controls the entire point family simultaneously.

[source]: https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261027-contraction-and-flop-inertia/tangent-source-birational.md
[my]: https://arxiv.org/pdf/2012.14096
