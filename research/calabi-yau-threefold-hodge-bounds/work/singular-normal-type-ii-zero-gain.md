# Singular normal type-II zero-gain candidate

Research date: 2026-10-16. Status: new deductions and a scoped local model, pending independent mathematical review. This note concerns only singular normal degree-six and degree-seven exceptional del Pezzo surfaces. It does not prove positivity for every smoothing component. The established boundary calculation is in [type-ii-smoothing-depth.md](type-ii-smoothing-depth.md); the singular degree-eight case is treated separately there.

Batch-thirty-one update: [the full degree-six calculation](degree-six-type-ii-miniversal.md) treats all five singular normal degree-six surfaces. Each has exactly two reduced smoothing components, with gains one and two; together with the degree-seven calculation this closes the normal residual list below. Nonnormal degree seven remains separate and unresolved.

Batch-thirty update: [the full degree-seven miniversal calculation](degree-seven-type-ii-miniversal.md) resolves the missing abstract direction below. Its analytic base is $\mathbf C\{u,v,w\}/(uv,v^2)$, and every normal degree-seven type-II smoothing has gain one. The degree-six residual list remains open; the degree-seven discussion below records the input and earlier gap.

## Exact residual list

Let \(X\to Y\rightsquigarrow X_t\) be an actual primitive projective type-II transition, let \(E\subset X\) be its singular normal rational exceptional surface, and let \(F\) denote the chosen local Milnor fiber. Put

\[
d=K_E^2,\qquad a=b_2(E)-1,\qquad
g=h^{2,1}(X_t)-h^{2,1}(X).
\]

The accepted boundary argument gives

\[
g=0\quad\Longleftrightarrow\quad b_3(F)=0,\qquad b_2(F)=a.
\tag{1}
\]

If \(n_E\) is the number of exceptional curves in the minimal resolution of \(E\), then \(b_2(E)=10-d-n_E\). The geometric possibilities therefore give the following complete necessary list.

| Degree | Surface singularity | \(n_E\) | Required \(b_2(F)\) if \(g=0\) |
| --- | --- | --- | --- |
| \(7\) | \(A_1\) | \(1\) | \(1\) |
| \(6\) | \(A_1\), two geometric types | \(1\) | \(2\) |
| \(6\) | \(2A_1\) | \(2\) | \(1\) |
| \(6\) | \(A_2\) | \(2\) | \(1\) |
| \(6\) | \(A_2+A_1\) | \(3\) | \(0\) |

Every row also requires \(b_3(F)=0\). These are necessary topological candidates, not constructed smoothing branches. The two degree-six \(A_1\) types have respectively four and three lines. They correspond to a root in the \(A_2\) factor and a root in the \(A_1\) factor of \(K^\perp\cong A_2\oplus A_1\). The list follows from the weak del Pezzo root classification; see [Blache–Hallouin, §1 and Table 5](https://www.math.univ-toulouse.fr/~hallouin/Documents/ClassificationSingulardelPezzo.pdf#page=45). Their degree-seven discussion also gives the infinitely near blowup description used next.

## Degree-seven reduction

The minimal resolution of the degree-seven \(A_1\) surface is the blowup of \(\mathbf P^2\) at a point and then at an infinitely near point. Write \(H,E_1,E_2\) for the usual total-transform basis. The negative curves are

\[
R=E_1-E_2,\qquad B=E_2,\qquad C=H-E_1-E_2,
\]

with squares \(-2,-1,-1\), respectively. The anticanonical morphism contracts \(R\), while \(C\cdot R=0\). Thus \(C\subset E\) is a smooth \((-1)\)-curve contained in the smooth locus of \(E\). Adjunction gives

\[
N_{C/E}\simeq\mathcal O_{\mathbf P^1}(-1),\qquad
N_{E/X}|_C\simeq K_E|_C\simeq\mathcal O_{\mathbf P^1}(-1).
\]

The normal sequence splits because \(H^1(\mathbf P^1,\mathcal O)=0\). Consequently \(N_{C/X}\simeq\mathcal O(-1)^{\oplus2}\), and the ordinary local flop of \(C\) exists. This is a local modification over the contracted germ; no assertion is made that the single curve admits a projective flop in the original compact source.

After this flop the transformed surface \(E'\) is obtained by blowing down \(C\) on \(E\). On the minimal surface resolution this produces \(\mathbf F_2\), and its anticanonical model is the degree-eight quadric cone. The flopped curve \(C^+\) lies outside \(E'\) and meets it at the smooth point which is the image of \(C\). Contracting \(E'\) gives a partial modification

\[
W\longrightarrow Y
\]

whose exceptional set is the image of \(C^+\). Its only singular point is the known degree-eight quadric-cone contraction germ. In particular, its local link \(L'\) has \(H_3(L',\mathbf Q)=0\), and every smoothing Milnor fiber \(F'\) has \(b_3(F')=2\), by the degree-eight result linked from [type-ii-smoothing-depth.md](type-ii-smoothing-depth.md#singular-quadric-extension).

This gives a useful conditional implication. Suppose that a chosen smoothing of \(Y\), after a finite base change if necessary, lifts to a deformation of this particular \(W\to Y\), with the maps on general fibers isomorphisms. Decompose its large Milnor fiber into a neighborhood of the smoothing of the singular point of \(W\) and the complement. Their intersection is a collar of \(L'\). Mayer–Vietoris and \(H_3(L',\mathbf Q)=0\) give an injection

\[
H_3(F',\mathbf Q)\hookrightarrow H_3(F,\mathbf Q).
\]

Therefore \(b_3(F)\geq2\) and \(g\geq1\). This excludes zero gain **for every smoothing which admits that lift**.

The lifting assertion is not established here. Extending a central Weil divisor, or proving finite generation of its total-space divisorial algebra, does not by itself give the required central partial modification. A small map of fourfold total spaces can restrict to a divisorial map on the central threefold. [Tziolas, §2, especially the discussion before Example 2.1 and Theorem 2.4](https://arxiv.org/pdf/math/0210048#page=4), isolates precisely this problem. His sufficient constancy hypothesis for the number of crepant divisors fails for our smoothing, where that number drops from one to zero.

## Explicit degree-seven model

Let

\[
V=\operatorname{Bl}_p\mathbf P^3,\qquad
p=[1:0:0:0],\qquad L=2H-P,
\]

where \(P\) is the exceptional plane. Then \(-K_V=2L\), \(L^3=7\), and the \(L\)-embedding identifies \(V\) with the smooth degree-seven del Pezzo threefold. Its affine cone has ring

\[
R=\mathbf C[x_0x_i,\ x_ix_j\mid 1\leq i\leq j\leq3],
\tag{2}
\]

where each displayed quadratic monomial has ring degree one. The exponent semigroup consists of the nonnegative integer vectors of even total degree satisfying \(a_0\leq a_1+a_2+a_3\). Pair each occurrence of \(x_0\) with one of the other variables, then pair the remaining variables. This proves both the displayed generation and saturation in the even-total-degree lattice. Hence \(R\) is normal. It is Cohen–Macaulay and Gorenstein; the latter also follows from \(K_V=-2L\). The punctured cone is the smooth \(\mathbf C^*\)-bundle associated to \(L^{-1}\), so the cone singularity is isolated.

Inside \(A=\operatorname{Spec}R\), set

\[
Y_0=\{f=0\},\qquad
f=x_0x_1+x_2^2+(x_3^2)^2.
\tag{3}
\]

The degree-one term is the quadric \(x_0x_1+x_2^2=0\), which passes through \(p\), is smooth at \(p\), and has its unique \(A_1\) point at \([0:0:0:1]\). Its strict transform in \(V\) is the required degree-seven \(A_1\) del Pezzo surface.

Blowing up the cone vertex gives \(\operatorname{Tot}(L^{-1})\to A\). If \(s\) is its fiber coordinate, the strict transform of (3) has equation

\[
\ell+s q=0,\qquad \ell=x_0x_1+x_2^2,\quad q=x_3^4.
\]

Along a smooth point of \(E=\{\ell=0\}\subset V\), \(d\ell\ne0\). At its unique singular point, \(q\ne0\), so the derivative in the \(s\)-direction is nonzero. The strict transform is therefore smooth near all of \(E\). The canonical divisor of \(\operatorname{Tot}(L^{-1})\) is its zero section, while the strict transform of \(f=0\) is the negative of that section. Adjunction gives trivial canonical bundle on the resulting smooth threefold. Thus (3) is an actual local isolated Gorenstein germ with a smooth crepant blowup and exceptional surface \(E\).

This is not a compact projective example. Identification of every degree-seven \(A_1\) contraction with (3) would require a separate analytic uniqueness theorem. Nor does writing a smoothing by changing \(f\) identify every abstract smoothing component.

## Ambient rigidity

The ambient fourfold \(A\) is rigid. For an isolated toric Gorenstein singularity of dimension \(n\geq3\), [Steenbrink, the corollary following Theorem 4](https://www.numdam.org/item/10.5802/aif.1603.pdf#page=6), gives

\[
\dim T^1_A=\ell^{1,n-2}(A).
\]

Here \(n=4\). The circle-bundle description of the link \(K\) and the vanishing of odd cohomology of \(V\) give

\[
H^3(K,\mathbf Q)\simeq
\ker\bigl(L\cup:H^2(V,\mathbf Q)\to H^4(V,\mathbf Q)\bigr)=0
\]

by Hard Lefschetz. Thus \(T^1_A=0\).

Rigidity does not imply that hypersurface deformations inside \(A\) are versal. The next calculation shows that, in this example, they miss a nonzero tangent direction.

## Missing tangent direction

Write \(T^i_R=\operatorname{Ext}^i_R(\mathbb L_{R/\mathbf C},R)\). Then

\[
T^2_R\simeq\mathbf C,
\qquad (T^2_R)_k=0\text{ for }k\ne-2,
\qquad \mathfrak m_RT^2_R=0.
\tag{4}
\]

Here is a proof which also fixes the grading. Since \(R\) is Cohen–Macaulay of dimension four, every free term in the dual of a free cotangent-complex resolution has local cohomology zero below degree four. The local-cohomology triangle therefore identifies \(T^i_R\) with \(H^i(U,T_U)\) for \(i\leq2\), where \(U=A\setminus\{0\}\). On \(U\) the cotangent complex is the ordinary cotangent bundle. These statements can equally be applied after completion at the vertex, since the groups in question have finite length.

Let \(\mathcal A_L\) be the Atiyah extension

\[
0\longrightarrow\mathcal O_V
\longrightarrow\mathcal A_L
\longrightarrow T_V\longrightarrow0,
\]

whose class is \(c_1(L)\), up to the harmless sign determined by the bundle convention. The degree-\(k\) part of the pushforward of \(T_U\) is \(\mathcal A_L\otimes L^k\). Hence

\[
(T^2_R)_k=H^2(V,\mathcal A_L\otimes L^k).
\tag{5}
\]

Kodaira vanishing and Serre duality give \(H^2(V,L^k)=0\) for every integer \(k\). Also

\[
H^2(V,T_V\otimes L^k)
\simeq H^1(V,\Omega^1_V\otimes L^{-k-2})^\vee.
\]

For \(-k-2>0\), toric Bott vanishing kills the last group; [Fujino, Theorem 1.1](https://www.math.nagoya-u.ac.jp/~fujino/danilov-HP.pdf), supplies the needed vanishing. For \(-k-2<0\), the negative-twist Kodaira–Akizuki–Nakano theorem kills it because \(1+1<\dim V=3\). Thus only \(k=-2\) remains. At that weight,

\[
H^2(V,T_V\otimes L^{-2})\simeq H^1(V,\Omega^1_V)^\vee\simeq\mathbf C^2,
\qquad H^3(V,L^{-2})\simeq\mathbf C.
\]

The connecting map between these groups is dual to \(1\mapsto c_1(L)\), so it is surjective and has one-dimensional kernel. This proves (4) and (5). Positive-degree elements annihilate \(T^2_R\) because there is no other nonzero graded piece.

Now take any nonzero \(f\in\mathfrak m_R\) defining a Cartier hypersurface and put \(S=R/(f)\). The coefficient sequence \(0\to R\xrightarrow{f}R\to S\to0\), together with \(T^1_R=0\), gives

\[
\operatorname{Ext}^1_R(\mathbb L_{R/\mathbf C},S)
\simeq\ker(f:T^2_R\to T^2_R)\simeq\mathbf C.
\]

Cotangent transitivity for this regular hypersurface gives the exact sequence

\[
\operatorname{Der}_{\mathbf C}(R,S)
\longrightarrow S\longrightarrow T^1_S
\longrightarrow\operatorname{Ext}^1_R(\mathbb L_{R/\mathbf C},S)
\longrightarrow0.
\]

The middle map sends \(h\) to the deformation \(f+\epsilon h=0\). Consequently

\[
\dim\operatorname{coker}\bigl(T^1_{\mathrm{embedded}}\to T^1_S\bigr)=1.
\tag{6}
\]

This applies in particular to (3). Its embedded hypersurface deformations are not tangent-versal, despite ambient rigidity. The extra direction could be obstructed or could participate in another reduced component; equation (6) does not decide between those possibilities. Determining its obstruction equations, or proving the simultaneous partial-modification lift above, is the remaining step needed for an all-component degree-seven positivity theorem. The degree-six rows of the residual table remain open here.

## Divisor-extension target

Write \(a_i=x_0x_i\) and \(b_{ij}=x_ix_j\) in (2). The ambient cone contains the boundary affine three-space where all \(b_{ij}=0\); its intersection with (3) is the Weil plane

\[
D=\{b_{ij}=0\text{ for every }i,j,\ a_1=0\}\simeq\mathbf A^2.
\]

A precise possible next theorem is that every deformation of \(Y_0\) admitting an extension of the local divisor class \([D]\) is induced by deforming its hypersurface equation in \(A\), after any necessary finite base change. Together with the separate local Picard calculation for zero gain, this could reduce a hypothetical zero-gain branch to the embedded family. It would require a theorem about the full deformation of the divisor class or an appropriate unprojection construction. The one-dimensional tangent cokernel (6) alone proves neither that assertion nor that its extra direction obstructs extension of \([D]\).
