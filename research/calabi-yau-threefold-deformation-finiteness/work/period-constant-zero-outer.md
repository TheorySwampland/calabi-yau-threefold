# A zero-outer-energy pattern on the entire constant side

Date: 2026-10-14. Status: an explicit stable source tree, exact restrictions of the constant integral representation, independent symplectic normalizations, and polarized real CY-type variations on all normalized components. Every component has zero outer Higgs arrow. This is a counterpattern to forcing positive outer energy on the constant side from those componentwise conditions. It is not a construction of a degenerating VHS on the smooth ten-punctured base, and it does not supply compatible limiting flat gluing at the unipotent edge.

Continuation, 2026-10-14: the subsequent [rank-one collar estimate](period-rank-one-collar.md) and [actual gluing exclusion](period-constant-zero-outer-exclusion.md) prove that this specific three-component pattern cannot arise from a degeneration of actual horizontal period maps. The componentwise polarized variations recorded here remain valid; the obstruction concerns their simultaneous realization across the collars.

Later development (2026-10-14): the [normalization-independent gluing defect](period-constant-gluing-defect.md) forces a swap of the triple leaf outer plane and the root middle plane at the contracting unipotent edge. This excludes continuous flag matching under the stated additional condition, but actual VHS degeneration has not been shown to supply that condition. Exact flat gluing with escaping lattices still exists before specialization.

## Stable tree

Start from the constant six-puncture tuple

\[
(W,D,S,U,V,Q),\qquad
R=(SUV)^{-1},\qquad
A=WD,\qquad Q=A^{-1}R.
\tag{1}
\]

Here \([A,R]=I\) and \(A^6=I\), using the vectors of the [crossing construction](period-crossing-building.md). Pinch the two disjoint standard separating curves around \((W,D)\) and \((S,U,V)\). The three normalization components have tuples

\[
\begin{array}{c|c|c}
\text{Component}&\text{Tuple}&\text{Special-point count}\\\hline
\text{Pair leaf}&(W,D,A^{-1})&3\\
\text{Triple leaf}&(S,U,V,R)&4\\
\text{Root}&(A,R^{-1},Q)&3.
\end{array}
\tag{2}
\]

All three products equal the identity. These are actual subsurface restrictions of the fixed representation, with no braid required. This is the branch-size pattern \((2,3)\) with no original conifold retained on the root. The [positive-energy root exclusion](period-constant-root-pair.md) does not assert that this tree is impossible when the root outer energy is zero.

## Root normalization

Use \((e_1,e_2,f_1,f_2)\), put

\[
w=e_2+3f_1,\qquad d=f_2,\qquad r=f_1,\qquad c=e_1+3f_2.
\]

The symplectic plane \(F=\langle w,d\rangle\) has complement \(F^\perp=\langle r,c\rangle\). The matrix \(A\) acts with order six on \(F\) and identically on \(F^\perp\); \(R\) acts identically on \(F\) and unipotently on \(F^\perp\).

For \(\epsilon>0\), let \(G_\epsilon\) fix \(w,d\), send \(r\mapsto\epsilon r\), and send \(c\mapsto\epsilon^{-1}c\). Explicitly,

\[
G_\epsilon=
\begin{pmatrix}
\epsilon^{-1}&0&0&0\\
0&1&0&0\\
0&3(1-\epsilon)&\epsilon&0\\
3(\epsilon^{-1}-1)&0&0&1
\end{pmatrix}\in\operatorname{Sp}_4(\mathbf R).
\tag{3}
\]

Then

\[
G_\epsilon A G_\epsilon^{-1}=A,
\qquad
G_\epsilon R G_\epsilon^{-1}=I+\epsilon^2N_r,
\]

and hence the normalized root tuple converges to

\[
\boxed{(A,I,A^{-1}).}
\tag{4}
\]

The original root representation already has the fixed line \(\mathbf Rr\). Its semisimplification has the fixed plane \(F^\perp\). In particular, the rank at the original mixed puncture \(Q\) drops from three to two. No irreducible-character argument can forbid this: this root restriction is reducible before taking the limit.

The finite representation (4) admits a constant polarized Hodge flag. Assign \(F\) to types \((2,1)+(1,2)\), and assign the trivial plane \(F^\perp\) to types \((3,0)+(0,3)\). For example, with \(S=-J\), one can choose the middle line

\[
E^{2,1}=\mathbf C\bigl(w+e^{-\pi i/3}d\bigr),
\]

and the outer line \(E^{3,0}=\mathbf C(r-ic)\); their conjugates give the other two Hodge lines. The prescribed polarization signs hold. Both Higgs arrows vanish, so both root energies are zero.

## Pair leaf

The tuple \((W,D,A^{-1})\) preserves \(F\) and is trivial on \(F^\perp\). On the ordered basis \((w,d)\), its first two matrices are

\[
\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
\begin{pmatrix}1&0\\-1&1\end{pmatrix}.
\tag{5}
\]

This rank-two tuple is realized by the elliptic family

\[
\mathcal E_z:\quad y^2=x^3-3x+2-4z,
\qquad z\in\mathbf P^1\setminus\{0,1,\infty\}.
\tag{6}
\]

Its discriminant and classical \(j\)-invariant are

\[
\Delta=6912z(1-z),\qquad j=\frac{432}{z(1-z)}.
\tag{7}
\]

It has two fibers of type \(I_1\), and the minimal model at infinity has coefficient orders \((4,5,10)\), giving type \(II^*\). This is the surface \(X_{211}\) in [Miranda–Persson, Table 5.2 and its proof, pp. 546–547](https://www.math.colostate.edu/~miranda/preprints/Miranda-Persson1986_Article_OnExtremalRationalEllipticSurf.pdf). After changing the base coordinate, their displayed equation is (6).

The two nodal monodromies are positive primitive transvections. Their product has trace one, because the third monodromy has order six with primitive sixth-root eigenvalues. If their vanishing vectors have pairing \(m\), the product trace is \(2-m^2\); hence \(|m|=1\). They therefore admit a symplectic marking giving exactly (5), and the third matrix is forced to be \(A^{-1}\).

Put the elliptic Hodge lines in types \((2,1),(1,2)\), and add a constant polarized outer plane on \(F^\perp\). This gives a polarized real weight-three variation with Hodge numbers \((1,1,1,1)\), the exact pair-leaf representation, and outer arrow zero. Its middle energy is \(1/6\): the elliptic \(j\)-map has degree two, or equivalently its middle parabolic Hodge line has degree \(1/6\).

The finite node also matches the root Hodge assignment: the root sees \(A\) on its middle plane and the pair leaf sees \(A^{-1}\) on its middle plane. Their finite characters are inverse on each Hodge line. Thus the pattern does not require switching the finite eigenplane between the outer and middle Hodge positions across this edge.

## Triple leaf

Let \(E=\langle r,s\rangle\), with \(\omega(r,s)=3\). The tuple \((S,U,V,R)\) is trivial on \(E^\perp\). In the ordered basis \((r,s)\), its four matrices, displayed starting with \(R\), are

\[
\begin{aligned}
R&=\begin{pmatrix}1&3\\0&1\end{pmatrix},&
S&=\begin{pmatrix}1&0\\-3&1\end{pmatrix},\\
U&=\begin{pmatrix}-2&3\\-3&4\end{pmatrix},&
V&=\begin{pmatrix}-5&12\\-3&7\end{pmatrix}.
\end{aligned}
\tag{8}
\]

They generate the principal level-three group \(\Gamma(3)\), with primitive positive parabolics at the four cusp classes \(\infty,0,1,2\). The same generating matrices are computed for the cubic elliptic pencil in [D'Auria–Ferrara, equation (2.21), p. 11](https://arxiv.org/pdf/hep-th/9306020). The product relation used here is \(RSUV=I\), verified directly; it does not use the product ordering printed beside that paper's matrices.

The Hesse pencil is the universal elliptic family over the level-three modular curve, and its four singular fibers have type \(I_3\); see [Artebani–Dolgachev, §2, pp. 4–6](https://arxiv.org/pdf/math/0611590). Its base is a four-punctured projective line. The peripheral tuple in (8) gives its standard representation after choosing a geometric marking: the generators give \(\Gamma(3)\), and the four primitive positive cusp classes are distinct. The resulting peripheral-preserving isomorphism of four-punctured-sphere groups identifies the markings.

Use this elliptic VHS on \(E\), placing its Hodge lines in types \((2,1),(1,2)\), and put a constant outer Hodge pair on \(E^\perp\). Scaling the rank-two elliptic polarization by the positive factor three matches the restriction of the fixed ambient polarization. This gives the exact triple-leaf representation with zero outer arrow. Its middle energy is one, the degree of the Hodge line of this rational semistable elliptic surface.

## Energy and limitation

The component pattern has

| Component | Outer energy | Middle energy |
| --- | ---: | ---: |
| Pair leaf | \(0\) | \(1/6\) |
| Triple leaf | \(0\) | \(1\) |
| Root limit | \(0\) | \(0\) |
| Total on the constant side | \(0\) | \(7/6\) |

Thus a positive lower bound for the outer energy of the entire constant side cannot follow just from its original dense image, the existence of polarized pure component representations, the integral character constraints, or independent normalization of its subsurface restrictions. In this concrete tree the dense image is distributed between two rank-two leaf groups, while the root unipotent action disappears.

The unipotent edge must be kept distinct from an ordinary glued limiting local system. Its triple-leaf monodromy is the nontrivial positive transvection \(R\), while the independently normalized root monodromy is the identity. They are not inverse as matrices in a common limiting lattice. At the finite edge the inverse monodromy and Hodge assignments do match. A smoothing theorem controlling the unipotent edge and the exterior of the six-point side is still missing. No sequence of horizontal period maps on the original smooth ten-punctured curves is constructed here, and the global energy budget on that exterior side has not been matched.

The [exact certificate](period-constant-zero-outer.py) checks the actual source-component products, the symplectic normalization and rank loss, the level-three matrices, and the discriminant and infinity orders of (6). Run with

```sh
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/period-constant-zero-outer.py
```
