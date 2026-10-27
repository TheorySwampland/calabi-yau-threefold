# The nonreduced trace algebra and its remaining width

Date: 2026-10-26. Status: a new conditional curvilinearity theorem for the actual kernel, an exact formula for all infinitesimal neighborhoods, and an unbounded local obstruction to deriving a length estimate from the listed normal and Artin-algebra constraints alone. No global Fourier–Mukai example with unbounded length is constructed. The deductions await independent review.

## Setting and result

Retain the expected-codimension nodal common-point setting of the [source constraint](general-common-point-source-constraint.md), [trace selection](general-common-point-trace-selection.md), and [canonical vertex](general-common-point-canonical-vertex.md).

In particular, \(B\subset Y\) is the full local complete intersection degeneracy curve on a smooth strict Calabi–Yau threefold. Its connected components \(B_i\) have

\[
A_i=H^0(B_i,\mathcal O_{B_i}),\qquad
b_i=\dim_{\mathbf C}A_i,\qquad H^1(B_i,\mathcal O_{B_i})=0.
\tag{1}
\]

The node Hessian gives

\[
N_{B_i/Y}=M_{i,1}^{-1}\oplus M_{i,2}^{-1},\qquad
M_{i,1}M_{i,2}=\omega_{B_i}^{-1},
\tag{2}
\]

where both \(M_{i,j}\) are globally generated. The actual point-object calculation gives

\[
\sum_i h^0(B_i,N_{B_i/Y})\le3.
\tag{3}
\]

At the canonical contraction point, each \(A_i\) is an algebra quotient of an Artinian complete intersection \(R_i\), with

\[
0\longrightarrow A_i^*\longrightarrow R_i\longrightarrow A_i
\longrightarrow0,
\qquad
\operatorname{length}R_i=2b_i.
\tag{4}
\]

The kernel is square zero and self-annihilating. The ambient canonical threefold germ is cDV, so \(\operatorname{edim}R_i\le4\).

There are three conclusions.

* The Hessian splitting determines the cohomology of every ordinary infinitesimal neighborhood of \(B_i\), with no reducedness assumption.
* In the concentrated-trace branch, numerical three-connectedness of the geometric generic tangent curve forces every \(A_i\) to be curvilinear. Thus all non-Gorenstein trace algebras are excluded from that branch.
* Even after curvilinearity, conditions (1)–(4), the cDV condition, and the local nodal equation permit arbitrary nilpotent order. A width-\(n\) pagoda has \(b_i=n\) and \(h^0(N_{B_i/Y})=0\) for every \(n\).

The last point is a local-package obstruction, not a counterexample to the global categorical problem.

## Every infinitesimal neighborhood

Write \(B_i^{(m)}\) for the subscheme defined by \(I_{B_i}^m\), so \(B_i^{(1)}=B_i\). Then

\[
\boxed{\qquad
H^1(B_i^{(m)},\mathcal O_{B_i^{(m)}})=0,\qquad
h^0(B_i^{(m)},\mathcal O_{B_i^{(m)}})
=b_i\,\frac{m(m+1)(2m+1)}6.
\qquad}
\tag{5}
\]

This follows uniformly from the actual Hessian splitting.

First, curve duality and (1) give \(H^0(\omega_{B_i})=0\). If \(G\) is any globally generated line bundle on \(B_i\), then

\[
H^0(\omega_{B_i}\otimes G^{-1})=0.
\]

Indeed, a nonzero section could be multiplied by a global section of \(G\) that generates at a point where it is nonzero. The product would be a nonzero section of \(\omega_{B_i}\), including when the original section is nilpotent. Serre duality therefore gives

\[
H^1(B_i,M_{i,1}^aM_{i,2}^c)=0
\quad(a,c\ge0).
\tag{6}
\]

Set \(d_j=\deg M_{i,j}\). Since \(\chi(\mathcal O_{B_i})=b_i\), duality gives \(\deg\omega_{B_i}=-2b_i\), and hence \(d_1+d_2=2b_i\). Riemann–Roch and (6) yield

\[
\begin{aligned}
h^0\!\left(B_i,\operatorname{Sym}^rN_{B_i/Y}^\vee\right)
&=\sum_{a=0}^r\left(b_i+a d_1+(r-a)d_2\right)\\
&=(r+1)^2b_i,\\
H^1\!\left(B_i,\operatorname{Sym}^rN_{B_i/Y}^\vee\right)&=0.
\end{aligned}
\tag{7}
\]

Because \(B_i\) is a regular immersion,

\[
I_{B_i}^r/I_{B_i}^{r+1}
=\operatorname{Sym}^rN_{B_i/Y}^\vee.
\tag{8}
\]

Apply (7) successively to the exact sequences of the ordinary thickenings. The restriction maps on global functions are surjective, and summing \((r+1)^2b_i\) gives (5).

Thus the dimensions start with

\[
b_i,\quad 5b_i,\quad 14b_i,\quad 30b_i,\ldots
\]

and the associated conormal cohomology has Hilbert series

\[
\sum_{r\ge0}
h^0\!\left(\operatorname{Sym}^rN_{B_i/Y}^\vee\right)t^r
=b_i\,\frac{1+t}{(1-t)^3}.
\tag{9}
\]

This exact quadratic-cone-shaped growth retains the full scheme \(B_i\). Its coefficient \(b_i\) is not bounded by the formula.

## A curvilinearity theorem from the actual trace

Let \(C\) be the geometric generic tangent fiber of the graph \(\operatorname{Bl}_B Y\to\mathbf P^2\). The preceding note proves that \(C\) is a connected Gorenstein curve of arithmetic genus \(b+1\), where \(b=\sum b_i\), and that its canonical divisor cut by the exceptional divisor decomposes as

\[
D=\coprod D_i,\qquad \operatorname{length}D_i=2b_i.
\tag{10}
\]

Over the geometric generic field \(\mathbf K\), the exceptional algebra has an \(A\)-linear exact sequence

\[
0\longrightarrow A\otimes\mathbf K
\longrightarrow H^0(D,\mathcal O_D)
\longrightarrow A^*\otimes\mathbf K
\longrightarrow0,
\qquad A=\prod_iA_i.
\tag{11}
\]

The image of the complete canonical restriction map is

\[
\ker\ell+\mathbf K\,t,\qquad t\bmod A=\ell.
\tag{12}
\]

These facts use the actual kernel and node Hessian; they are not assertions about an arbitrary local contraction.

**Theorem.** Suppose \(\ell\) is a residue evaluation on one factor of \(A\), and suppose \(C\) is numerically three-connected. Then, for every connected component,

\[
\boxed{\qquad A_i\simeq\mathbf C[t]/(t^{b_i}).\qquad}
\tag{13}
\]

In particular, any non-Gorenstein factor, or any factor of embedding dimension at least two, forces the geometric generic tangent curve to fail numerical three-connectedness.

To prove this, the previous canonical nonembedding argument and [Catanese–Franciosi–Hulek–Reid, *Embeddings of curves and surfaces*, Theorem 3.6](https://people.dm.unipi.it/franciosi/lavori/embeddings.pdf#page=10) make \(C\) honestly hyperelliptic. Its canonical map factors as a finite flat double cover

\[
h:C\longrightarrow\mathbf P^1
\]

followed by the degree-\(b\) Veronese embedding.

The scheme-theoretic canonical image of each \(D_i\) is exactly \(\operatorname{Spec}(A_i\otimes\mathbf K)\). For a factor on which \(\ell\) is zero, equation (12) restricts to the full subalgebra \(A_i\); it contains the unit, so its affine coordinate algebra is \(A_i\).

For the factor on which \(\ell\) is residue evaluation, let \(\mathfrak n_i\) be its maximal ideal. Equation (12) restricts to \(\mathfrak n_i+\mathbf Kt_i\). Canonical generation makes \(t_i\) a unit on \(D_i\). Multiplication by it preserves \(\mathfrak n_i\), since the quotient in (11) sends \(at_i\) to \(a\ell=0\). The product is nilpotent and lies in \(A_i\), so it lies in \(\mathfrak n_i\). This injective map of finite-dimensional vector spaces is an automorphism. Hence

\[
\mathfrak n_i/t_i=\mathfrak n_i,
\]

and the canonical affine coordinates again generate precisely \(A_i\).

A finite subscheme of the smooth curve \(\mathbf P^1_{\mathbf K}\) is curvilinear. Therefore the embedding dimension of \(A_i\otimes\mathbf K\), and hence of \(A_i\), is at most one. Since \(A_i\) is a connected local Artin \(\mathbf C\)-algebra, (13) follows. Moreover \(D_i\) is the full double-cover preimage of that subscheme: it is contained in that preimage, and both have length \(2b_i\).

The theorem is conditional on numerical three-connectedness. This condition holds, for example, for a geometrically integral tangent fiber; it is not silently imposed on a general nonreduced blowup.

The curvilinear conclusion does not identify the actual functional with a Frobenius trace. On \(\mathbf C[t]/(t^n)\), a functional is Frobenius precisely when it is nonzero on \(t^{n-1}\). Residue evaluation is not Frobenius for \(n>1\).

## An arbitrary-width local obstruction

The remaining curvilinear length is genuinely invisible to (1)–(4). Consider, for any \(n\ge1\),

\[
W_n=\{xy=z^2-t^{2n}\}\subset\mathbf A^4.
\tag{14}
\]

This is the standard pagoda hypersurface. For its contraction algebra and width, see [Donovan–Wemyss, *Noncommutative deformations and flops*, Examples 3.10 and 3.12](https://eprints.gla.ac.uk/130831/1/130831.pdf#page=19). The following chart calculation establishes the particular thickening and normal bundle needed here.

A smooth projective small resolution over \(W_n\) has two affine charts

\[
U=\operatorname{Spec}\mathbf C[a,u,t],\qquad
V=\operatorname{Spec}\mathbf C[c,v,t],
\]

with maps

\[
\begin{array}{lll}
U:&x=a,& z=au+t^n,\quad y=au^2+2ut^n,\\
V:&y=c,& z=cv-t^n,\quad x=cv^2-2vt^n,
\end{array}
\tag{15}
\]

and overlap

\[
v=u^{-1},\qquad c=u^2a+2ut^n.
\tag{16}
\]

The charts are smooth, and the only exceptional support is a rational curve. The map is small and crepant. The hypersurface is isolated cDV: a general surface section has a Du Val singularity. Its embedding dimension is four.

Take the parameter ideal \((x,y,z)\) downstairs. Its Artin complete-intersection quotient is

\[
R_n=\mathbf C[t]/(t^{2n}).
\tag{17}
\]

Its scheme-theoretic pullback \(B_n\) is cut out by \((a,t^n)\) on \(U\), and by \((c,t^n)\) on \(V\). Hence

\[
B_n\simeq\mathbf P^1\times\operatorname{Spec}A_n,
\qquad A_n=\mathbf C[t]/(t^n).
\tag{18}
\]

It follows that \(B_n\) is a proper local complete intersection curve,

\[
H^1(\mathcal O_{B_n})=0,\qquad
h^0(\mathcal O_{B_n})=n,\qquad
\omega_{B_n}=\mathcal O_{\mathbf P^1}(-2)\otimes A_n.
\tag{19}
\]

The conormal transition is the crucial point. From (16), its frames transform by

\[
\begin{pmatrix}c\\t^n\end{pmatrix}
=
\begin{pmatrix}u^2&2u\\0&1\end{pmatrix}
\begin{pmatrix}a\\t^n\end{pmatrix}.
\tag{20}
\]

This is the nontrivial Euler extension

\[
0\longrightarrow\mathcal O
\longrightarrow\mathcal O(1)^{\oplus2}
\longrightarrow\mathcal O(2)\longrightarrow0
\]

over the Artin base \(A_n\): its extension coefficient is the unit \(2\). Consequently

\[
\boxed{\quad
N_{B_n/Y_n}=\mathcal O_{\mathbf P^1}(-1)^{\oplus2}\otimes A_n,
\qquad h^0(N_{B_n/Y_n})=0.
\quad}
\tag{21}
\]

In particular, it is incorrect to assign the normal bundle \(\mathcal O\oplus\mathcal O(-2)\) to this full width-\(n\) thickening merely from the normal type of the reduced curve. The highest-order gluing term in (20) changes the full normal bundle.

The Hessian normal data (2) hold with

\[
M_1=M_2=\mathcal O_{\mathbf P^1}(1)\otimes A_n.
\tag{22}
\]

Both are globally generated, and their product is \(\omega_{B_n}^{-1}\). A nondegenerate binary form on the two summands gives the required abstract Hessian splitting.

The local dual extension is

\[
0\longrightarrow(t^n)/(t^{2n})
\longrightarrow R_n\longrightarrow A_n\longrightarrow0.
\tag{23}
\]

Its kernel is square zero, self-annihilating, and isomorphic to \(A_n^*\) as an \(A_n\)-module. Thus the complete-intersection condition, the cDV condition, the dual extension, and even the stronger normal bound \(h^0N_B=0\) all allow

\[
b_i=n\longrightarrow\infty.
\tag{24}
\]

## What the local node does not prohibit

The local nodal model also does not bound this order. On a chart of \(Y_n\), consider curves in a smooth three-dimensional source chart with coordinates \((U,V,W)\), given by

\[
W=0,\qquad UV+aV+t^nU=0.
\tag{25}
\]

The origin belongs to every curve. At that origin, the rank-drop ideal is \((a,t^n)\). Translating the two curve coordinates rewrites the equation as

\[
(U+a)(V+t^n)=at^n.
\]

Thus all fibers are smooth or nodal, and the common point is a node precisely along the full scheme \((a,t^n)\). The exponent \(n\) is unrestricted by this local equation.

Equation (25) is only a chartwise construction. It does not glue a proper family of connected curves in one fixed projective Calabi–Yau source, and it does not produce a Fourier–Mukai equivalence. That distinction is essential.

Likewise, choosing residue evaluation on \(A_n\) gives a rank-one multiplication pairing

\[
A_n\longrightarrow A_n^*,\qquad
a\longmapsto a\,\operatorname{ev}_0,
\tag{26}
\]

which is degenerate for \(n>1\). This shows compatibility of a concentrated functional with the displayed local algebraic conditions. It does not show that the actual global Fourier–Mukai functional can be chosen this way.

## The remaining global condition

No uniform length estimate can follow solely from cDV embedding dimension, the Artin complete-intersection extension, \(H^1(\mathcal O_B)=0\), the split globally generated conormal data, or the bound \(h^0(N_B)\le3\). The single arbitrary-width family above satisfies all of them, and also satisfies the exact neighborhood growth (5).

The actual kernel does provide a stronger selection rule: if the concentrated branch has a numerically three-connected tangent fiber, all trace factors must be curvilinear by (13). Non-Gorenstein trace algebras must instead lie in the failure of numerical three-connectedness. The remaining curvilinear factors can still have arbitrary local width; the pagoda calculation identifies that obstacle precisely.

What has not been supplied by the local model is the global ideal-kernel equivalence, the spherical bundle with global cohomology \((3,1,0,0)\), the nef and big polarization with \(L^3=2b\) and \(h^0(L)=b+2\), or the actual fixed-source deformation and its functional \(\ell\). Excluding concentrated residue evaluation on the arbitrary-width factors must use one of those global constraints. No Frobenius assertion, unconditional nilpotence bound, or new global deformation family is claimed.
