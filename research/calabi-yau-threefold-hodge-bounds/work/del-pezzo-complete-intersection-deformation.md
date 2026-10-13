# Complete deformation family for two del Pezzo constructions

Research date: 2026-10-14. This is a new local deformation calculation, pending independent review. It shows that the two indicated equation families realize the full local deformation spaces, rather than only subfamilies of the stated dimensions.

## Result

Consider either of the following smooth regular complete intersections:

\[
\begin{aligned}
X&\subset\mathbf P^3\times\mathbf P^2,
&\deg(X)&=((2,1),(2,2)),\\
Y&\subset\operatorname{Bl}_p\mathbf P^3\times\mathbf P^2,
&[Y]&=(2H-E+V)(2H-E+2V).
\end{aligned}
\tag{1}
\]

Here $H$ is pulled back from $\mathbf P^3$, $E$ is the exceptional divisor, and $V$ is the hyperplane class of the second factor. For **every smooth regular member** of either family, varying the two equations in the fixed ambient variety gives a surjective Kodaira–Spencer map. Consequently each family is locally complete, with a local Kuranishi slice of dimension $62$ for $X$ and $56$ for $Y$.

In particular, a general complete intersection in either presentation can be used as a general local deformation of the corresponding reached threefold. There are no additional infinitesimal deformation directions requiring a deformation of the ambient variety.

## Common notation

Write

\[
(B,L)=\begin{cases}
(\mathbf P^3,2H),\\
(\operatorname{Bl}_p\mathbf P^3,2H-E),
\end{cases}
\qquad
A=B\times\mathbf P^2,
\quad L_1=L+V,\quad L_2=L+2V.
\tag{2}
\]

Both choices satisfy $-K_B=2L$, and hence

\[
L_1+L_2=-K_A.
\tag{3}
\]

Let $Z=V(f,g)\subset A$ be a smooth regular intersection with $f\in H^0(A,L_1)$ and $g\in H^0(A,L_2)$. All tensor products and twists below use the line bundles represented by these divisor symbols.

## Ambient cohomology

The elementary cohomology data needed from $B$ are

\[
H^i(B,\mathcal O_B)=0\ (i>0),
\qquad H^i(B,\mathcal O_B(-L))=0\ \text{for every }i,
\tag{4}
\]

and

\[
H^i(B,L)=0\ (i>0),\qquad H^1(B,T_B)=0.
\tag{5}
\]

For $B=\mathbf P^3$ these follow from line-bundle cohomology and the Euler sequence. The dimensions are $h^0(B,L)=10$ and $h^0(B,T_B)=15$.

For the blowup, use the quotient convention

\[
B=\mathbf P_{\mathbf P^2}(\mathcal O\oplus\mathcal O(1)),
\qquad R=\pi^*\mathcal O_{\mathbf P^2}(1)=H-E,
\qquad L=H+R.
\tag{6}
\]

The line bundle $\mathcal O_B(-L)$ has degree $-1$ on each $\mathbf P^1$ fiber, so all its direct images under $\pi$ vanish. Also

\[
\pi_*L=\mathcal O(1)\oplus\mathcal O(2),
\]

with vanishing higher direct images. Thus $h^0(B,L)=3+6=9$, with no positive-degree cohomology. The bundles $\mathcal O_B$, $\mathcal O_B(H)$, and $\mathcal O_B(E)$ likewise have no positive-degree cohomology; their spaces of sections have dimensions $1,4,1$ respectively.

The relative Euler sequence and tangent sequence are

\[
\begin{aligned}
0&\longrightarrow\mathcal O_B
\longrightarrow\mathcal O_B(H)\oplus\mathcal O_B(E)
\longrightarrow T_{B/\mathbf P^2}\longrightarrow0,\\
0&\longrightarrow T_{B/\mathbf P^2}
\longrightarrow T_B
\longrightarrow\pi^*T_{\mathbf P^2}\longrightarrow0.
\end{aligned}
\tag{7}
\]

They give $h^0(T_{B/\mathbf P^2})=4$, $H^1(T_{B/\mathbf P^2})=0$, and then

\[
h^0(B,T_B)=4+8=12,\qquad H^1(B,T_B)=0.
\tag{8}
\]

Both ambient varieties $A$ have diagonal Hodge numbers: this follows from the projective-space and projective-bundle formulas. Since $\dim A=5$,

\[
T_A\otimes K_A\simeq\Omega_A^4,
\qquad H^q(A,T_A\otimes K_A)=0\quad(0\leq q\leq3).
\tag{9}
\]

Finally, $H^1(A,T_A)=0$ and $h^0(A,T_A)=h^0(B,T_B)+8$, giving respectively $23$ and $20$ ambient vector fields.

## Restricted tangent bundle

For $j=1,2$, the product splitting gives

\[
T_A(-L-jV)=
\bigl(T_B(-L)\boxtimes\mathcal O_{\mathbf P^2}(-j)\bigr)
\oplus
\bigl(\mathcal O_B(-L)\boxtimes T_{\mathbf P^2}(-j)\bigr).
\tag{10}
\]

Both summands are acyclic. In the first, $\mathcal O_{\mathbf P^2}(-1)$ and $\mathcal O_{\mathbf P^2}(-2)$ are acyclic; in the second, use (4). Thus $T_A(-L_1)$ and $T_A(-L_2)$ have no cohomology in any degree.

Put $G=T_A\otimes\mathcal I_Z$. The twisted Koszul sequence is

\[
0\longrightarrow T_A\otimes K_A
\longrightarrow T_A(-L_1)\oplus T_A(-L_2)
\longrightarrow G\longrightarrow0.
\tag{11}
\]

Equations (9)–(11) give $H^q(A,G)=0$ for $q=0,1,2$. Therefore

\[
H^0(A,T_A)\xrightarrow{\sim}H^0(Z,T_A|_Z),
\qquad H^1(Z,T_A|_Z)=0.
\tag{12}
\]

This vanishing is independent of the coefficients of $f$ and $g$, as long as their intersection is smooth and regular.

## Normal bundle and polynomial deformation

The normal bundle is $N_{Z/A}=L_1|_Z\oplus L_2|_Z$. The two line-bundle Koszul resolutions have left terms $-L_2$ and $-L_1$, respectively, which are acyclic by Künneth. Their middle terms are

\[
\mathcal O_A\oplus\mathcal O_A(-V)
\quad\text{and}\quad
\mathcal O_A(V)\oplus\mathcal O_A.
\tag{13}
\]

Consequently ambient sections restrict surjectively onto both normal summands, with kernels

\[
\ker\bigl(H^0(A,L_1)\to H^0(Z,L_1|_Z)\bigr)=\mathbf C f,
\]

\[
\ker\bigl(H^0(A,L_2)\to H^0(Z,L_2|_Z)\bigr)
=fH^0(A,V)\oplus\mathbf C g.
\tag{14}
\]

Writing $r=h^0(B,L)$ gives

\[
h^0(Z,L_1|_Z)=3r-1,
\qquad h^0(Z,L_2|_Z)=6r-4,
\qquad h^0(N_{Z/A})=9r-5.
\tag{15}
\]

The same resolutions give $H^i(Z,L_j|_Z)=0$ for every $i>0$, in particular $H^1(Z,N_{Z/A})=0$.

Adjunction gives $K_Z\simeq\mathcal O_Z$. The untwisted Koszul resolution gives $h^0(\mathcal O_Z)=h^3(\mathcal O_Z)=1$ and $h^1(\mathcal O_Z)=h^2(\mathcal O_Z)=0$: its negative middle terms are acyclic, while its left term is $K_A$. Thus $H^0(Z,T_Z)=0$, by contraction with a holomorphic volume form and $h^{2,0}(Z)=0$.

The tangent-normal sequence and (12) now give an exact sequence

\[
0\longrightarrow H^0(Z,T_A|_Z)
\longrightarrow H^0(Z,N_{Z/A})
\longrightarrow H^1(Z,T_Z)\longrightarrow0.
\tag{16}
\]

All dimensions are therefore determined:

| Threefold factor $B$ | $r$ | Equation parameter dimension | $h^0(N_{Z/A})$ | $h^0(T_A|_Z)$ | $h^1(T_Z)$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| $\mathbf P^3$ | $10$ | $90$ | $85=29+56$ | $23$ | $62$ |
| $\operatorname{Bl}_p\mathbf P^3$ | $9$ | $81$ | $76=26+50$ | $20$ | $56$ |

The five-dimensional kernel from equation parameters to normal sections consists of the two equation rescalings and the three changes $g\mapsto g+\ell f$, with $\ell\in H^0(A,V)$. Ambient vector fields then account for the remaining infinitesimally trivial directions in (16).

## Completeness and scope

The open locus of smooth regular equation pairs is a smooth parameter space carrying a smooth projective family. Its Kodaira–Spencer map is restriction of equation variations to $H^0(N_{Z/A})$, followed by the boundary map in (16). Both maps are surjective. The original completeness theorem of [Kodaira–Spencer, *A theorem of completeness for complex analytic fibre spaces*, Acta Mathematica 100 (1958), theorem on p. 282](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5869-11511_2007_Article_BF02559541.pdf) therefore applies at every smooth member.

A local slice transverse to the Kodaira–Spencer kernel has dimension $62$ or $56$ and realizes the full Kuranishi germ. One may also see smoothness of that germ directly: its local embedding in $H^1(T_Z)$ receives the classifying map from the smooth equation parameter space with surjective differential, so the analytic submersion theorem forces the germ to be open in $H^1(T_Z)$.

This supplies the local completeness needed when using a sufficiently general equation representative for deformation-class transport. It does not assert that one fixed embedding or projection extends along every path in the entire global deformation class. Statements about all members of that class still use the separately established transport argument.
