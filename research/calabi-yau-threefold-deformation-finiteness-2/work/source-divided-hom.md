# Actual ideal-kernel cohomology and divided restriction

Date: 2026-10-28. Status: a complete deduction at the retained actual nodal ideal-kernel scope, awaiting independent review. The original full support and its transformed point object are retained throughout.

## Result

In the actual setting of [the singular-tangent note](source-singular-tangent.md), every transformed point object satisfies

\[
\boxed{H^0(Y,M_x)=H^1(Y,M_x)=0.}
\tag{H1}
\]

At a noncommon nonflat point, its torsion line on the full effective Cartier support therefore satisfies

\[
\boxed{H^0(S,T)=H^1(S,T)=0,
\qquad T=\omega_S\otimes\lambda^{-1}.}
\tag{H2}
\]

For the actual common-vanishing decomposition \(S=D+R\), this gives the exact restriction identity

\[
\boxed{
w=h^0(R,T|_R)
=h^1(D,\omega_D\otimes\lambda_D^{-1})
=h^1(D,\lambda_D),
\qquad \lambda_D=\lambda|_D.
}
\tag{H3}
\]

The support \(S\), common divisor \(D\), and residual divisor \(R\) may be reducible or nonreduced, and \(D\) and \(R\) may share reduced components. Formula (H3) transfers the retained restriction term to the bounded common divisor. Its subsequent uniform bound is developed in [the divided-restriction note](source-divided-restriction.md).

The proof uses rational singularities of the actual incidence fourfold, Kollár's torsion-freeness and decomposition theorems, and simplicity under the actual equivalence. It requires no projective-dimension or local-freeness assertion for the sheaf of canonical forms pushed forward to the source. It does not identify \(R\) with a new transformed point support.

## Actual geometric hypothesis

Let \(X,Y\) be smooth connected strict projective Calabi–Yau threefolds over \(\mathbf C\). In particular,

\[
\omega_X\simeq\mathcal O_X,
\qquad \omega_Y\simeq\mathcal O_Y,
\qquad H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0.
\tag{H4}
\]

Let \(\mathcal Z\subset X\times Y\) be the actual integral incidence fourfold, with projections

\[
p:\mathcal Z\longrightarrow X,
\qquad e:\mathcal Z\longrightarrow Y.
\]

The morphism \(e\) is flat with connected reduced nodal curve fibers and a smooth general fiber. The generic fiber of \(p\) is a smooth geometrically integral curve. Both projections are projective. The retained ideal-kernel equivalence induces the transposed ideal-kernel equivalence

\[
\Theta=\Phi_{I_{\mathcal Z}}:D^b(X)\xrightarrow{\sim}D^b(Y),
\qquad M_x=\Theta(\mathcal O_x).
\tag{H5}
\]

If the given equivalence is initially written from \(Y\) to \(X\), (H5) follows by composing its inverse with derived duality on both threefolds. The equality of the dimensions and both trivial canonical bundles cancel the adjoint shift. The symbol \(M_x\) in (H1) may be interpreted as a derived object; at the noncommon point used in (H2), the retained torsion sequence makes it an actual coherent sheaf.

## Rationality of the incidence fourfold

At a smooth point of a fiber of \(e\), the total space is smooth. Near a node, the local nodal-morphism form, after an étale localization, is

\[
uv=f(y_1,y_2,y_3)
\tag{H6}
\]

over a smooth three-dimensional base. The smoothing function \(f\) is nonzero: otherwise that local node would persist over a nonempty open subset of the integral base, contrary to the smoothness of the general fiber.

The hypersurface (H6) is Gorenstein. Its singular locus lies in

\[
u=v=f=0,
\]

which has dimension at most two. Thus the integral fourfold is regular in codimension one and satisfies \(S_2\), so it is normal.

Fix the node under consideration. Choose two regular base parameters \(s_1,s_2\) such that their common zero is a smooth curve germ and the restriction of \(f\) to that curve is nonzero. This is possible by choosing a general direction outside the zero locus of the first nonzero homogeneous term of \(f\). With a parameter \(t\) on the curve, the restricted function is a unit times \(t^m\), for some \(m\ge1\). Rescaling one of \(u,v\) by that unit identifies the transverse surface germ with

\[
uv=t^m.
\tag{H7}
\]

It is smooth for \(m=1\), and an \(A_{m-1}\) rational double point otherwise.

Projection of (H6) to \((s_1,s_2)\) is flat near the chosen point. Indeed, its source is Cohen–Macaulay of dimension four, its base is regular of dimension two, and its central fiber (H7) has dimension two; the local miracle-flatness criterion applies. [Elkik, *Singularités rationnelles et déformations*, §IV, Théorème 2, printed p. 145][elkik] then implies that the total space has a rational singularity there. This is the theorem about a rational point of one fiber over a smooth base point, so no assertion that all fibers of this transverse projection are rational is needed.

Consequently

\[
\boxed{\mathcal Z\text{ is normal Gorenstein with rational singularities}.}
\tag{H8}
\]

The local argument can be made in algebraic étale neighborhoods; the displayed one-variable normal form is its analytic or completed description. Rationality is local for the étale topology. No flatness or equidimensionality of the transposed projection \(p\) was used.

## The primary direct-image interface

Choose a projective resolution \(\rho:\widetilde{\mathcal Z}\to\mathcal Z\), and put \(q=p\rho\). Rationality and Grauert–Riemenschneider vanishing give

\[
R\rho_*\mathcal O_{\widetilde{\mathcal Z}}\simeq\mathcal O_{\mathcal Z},
\qquad
R\rho_*\omega_{\widetilde{\mathcal Z}}\simeq\omega_{\mathcal Z}.
\tag{H9}
\]

The required canonical-sheaf inputs are Kollár's *Higher direct images of dualizing sheaves I*, Theorem 2.1, and *II*, Theorem 3.1. They give torsion-freeness of every \(R^iq_*\omega_{\widetilde{\mathcal Z}}\) and the splitting of \(Rq_*\omega_{\widetilde{\mathcal Z}}\) into its cohomology sheaves. The author-primary statement [Kollár–Kovács, *Higher direct images of dualizing sheaves III*, arXiv:2508.16507v2, the paragraph following Corollary 5][kollar-kovacs] explicitly retains these two conclusions without equidimensionality. The proof of its Theorem 6 also records the resolution transfer (H9).

The generic fiber of \(q\) has dimension one. Therefore the higher direct images for \(i\ge2\) vanish generically, and torsion-freeness makes them vanish everywhere. Set

\[
V=p_*\omega_{\mathcal Z},
\qquad L=R^1p_*\omega_{\mathcal Z}.
\]

Here \(V\) is coherent and torsion-free, and \(L\) is torsion-free of rank one, since the generic fiber is a smooth geometrically connected curve. Thus

\[
Rp_*\omega_{\mathcal Z}\simeq V\oplus L[-1].
\tag{H10}
\]

The splitting need not be canonical. The argument below works with any such splitting and identifies its trace summand from the actual unit map.

## The trace summand from simplicity

Write \(\mathbb D_X=R\mathcal H om_X(-,\mathcal O_X)\) and

\[
A=Rp_*\mathcal O_{\mathcal Z}.
\]

Grothendieck duality, (H4), and the Gorenstein dimension difference give

\[
\mathbb D_XA\simeq Rp_*\omega_{\mathcal Z}[1]
\simeq V[1]\oplus L.
\tag{H11}
\]

Stein factorization and the geometrically connected generic fiber imply

\[
p_*\mathcal O_{\mathcal Z}=\mathcal O_X.
\tag{H12}
\]

Dualizing (H11) again and taking zeroth cohomology yields

\[
L^*:=\mathcal H om_X(L,\mathcal O_X)\simeq\mathcal O_X.
\tag{H13}
\]

Indeed, \(\mathbb D_XV[-1]\) has no zeroth cohomology, while the zeroth cohomology of \(\mathbb D_XL\) is \(L^*\).

Let \(u:\mathcal O_X\to A\) be the unit. Its dual is a trace map

\[
\mathbb D_Xu:V[1]\oplus L\longrightarrow\mathcal O_X.
\tag{H14}
\]

The component from \(V[1]\) is zero by negative Ext. The component from \(L\) is generically nonzero by duality on the smooth generic curve. Since (H13) identifies all global maps \(L\to\mathcal O_X\) with constants, this component is, after a nonzero scalar normalization, the natural injection into \(L^{**}\simeq\mathcal O_X\). Write its image as

\[
L\simeq I_W\subset\mathcal O_X,
\tag{H15}
\]

where \(W\) is a possibly empty subscheme of codimension at least two.

Let \(\pi_X:X\times Y\to X\), and define

\[
E=R\pi_{X*}I_{\mathcal Z},
\qquad G=\Theta^{-1}(\mathcal O_Y).
\]

Relative duality for \(\pi_X\) and the Fourier–Mukai adjoint formula give

\[
G\simeq\mathbb D_XE.
\tag{H16}
\]

In particular \(G\) is simple, because \(\Theta\) is an equivalence and \(H^0(Y,\mathcal O_Y)=\mathbf C\).

Pushing forward the actual ideal sequence gives the triangle

\[
E\longrightarrow\mathcal O_X\oplus\mathcal O_X[-3]
\longrightarrow A\longrightarrow E[1].
\tag{H17}
\]

The first summand maps to \(A\) by the unit \(u\). Dualizing, and using (H11), produces

\[
V[1]\oplus L\xrightarrow{\alpha}
\mathcal O_X\oplus\mathcal O_X[3]
\longrightarrow G\longrightarrow(V[1]\oplus L)[1].
\tag{H18}
\]

Suppose \(W\ne\varnothing\). Then \(H^0(X,L)=H^0(X,I_W)=0\), since all regular functions on \(X\) are constant. Calabi–Yau Serre duality gives

\[
\operatorname{Hom}(L,\mathcal O_X[3])
=\operatorname{Ext}^3(L,\mathcal O_X)
\simeq H^0(X,L)^*=0.
\tag{H19}
\]

Together with \(\operatorname{Hom}(V[1],\mathcal O_X)=0\), this makes \(\alpha\) block diagonal after reordering its summands. Its cone therefore splits as

\[
G\simeq\mathcal O_W\oplus
\operatorname{Cone}\bigl(V[1]\longrightarrow\mathcal O_X[3]\bigr).
\tag{H20}
\]

Both summands are nonzero: the second has cohomology \(\mathcal O_X\) in degree \(-3\). This contradicts simplicity. Hence \(W=\varnothing\), proving

\[
\boxed{L\simeq\mathcal O_X,
\qquad Rp_*\omega_{\mathcal Z}\simeq V\oplus\mathcal O_X[-1],}
\tag{H21}
\]

with trace equal to the identity on the indicated \(\mathcal O_X\)-summand of (H11).

This argument proves precisely the top-direct-image identification needed here from torsion-freeness, decomposition, duality, and the actual simplicity. A separate top-direct-image theorem is unnecessary.

## Cancellation and point cohomology

Use (H21) in (H18). The map to its degree-zero \(\mathcal O_X\) is zero from \(V[1]\) and the identity from \(\mathcal O_X\). Its other component from that latter summand is some

\[
\beta:\mathcal O_X\longrightarrow\mathcal O_X[3].
\]

The target automorphism \((a,b)\mapsto(a,b-\beta a)\) removes \(\beta\). Cancelling the identity summand leaves the distinguished triangle

\[
\boxed{
\mathcal O_X[3]\longrightarrow G\longrightarrow V[2]
\longrightarrow\mathcal O_X[4].
}
\tag{H22}
\]

For any closed point \(x\in X\) and \(j=0,1\),

\[
\operatorname{Hom}(V[2],\mathcal O_x[j])
=\operatorname{Ext}^{j-2}(V,\mathcal O_x)=0,
\]
\[
\operatorname{Hom}(\mathcal O_X[3],\mathcal O_x[j])
=\operatorname{Ext}^{j-3}(\mathcal O_X,\mathcal O_x)=0.
\tag{H23}
\]

The long exact Hom sequence of (H22) implies

\[
\operatorname{Hom}(G,\mathcal O_x[j])=0
\qquad(j=0,1).
\]

Transport through \(\Theta\) gives

\[
H^j(Y,M_x)
=\operatorname{Hom}(\mathcal O_Y,M_x[j])
\simeq\operatorname{Hom}(G,\mathcal O_x[j])=0,
\]

which proves (H1). The Ext groups used in (H23) have negative degree. No upper bound on the projective dimension of \(V\) is involved.

## The full torsion line and the divided term

At a noncommon nonflat point, the actual sequence is

\[
0\longrightarrow i_*T\longrightarrow M_x
\longrightarrow Q\longrightarrow0,
\qquad
T=\omega_S\otimes\lambda^{-1},
\qquad Q=I_C(-S).
\tag{H24}
\]

The nonzero effective divisor \(S\) gives \(H^0(Y,Q)=0\), since \(Q\subset\mathcal O_Y(-S)\). The cohomology sequence of (H24) and (H1) therefore imply (H2). The residual curve \(C\) may have components contained in \(S\); no proper-intersection condition enters this step.

For the full effective Cartier decomposition \(S=D+R\), the Cartier residual sequence is

\[
0\longrightarrow\mathcal O_D(-R)
\longrightarrow\mathcal O_S
\longrightarrow\mathcal O_R\longrightarrow0.
\tag{H25}
\]

Tensoring with the original line \(T\) is exact. Adjunction in \(Y\), with \(\omega_Y\simeq\mathcal O_Y\), identifies its left term as

\[
T|_D(-R)
=\mathcal O_D(S-R)\otimes\lambda_D^{-1}
=\omega_D\otimes\lambda_D^{-1}.
\tag{H26}
\]

Using both vanishings in (H2), the cohomology sequence gives a canonical isomorphism

\[
H^0(R,T|_R)\simeq
H^1(D,\omega_D\otimes\lambda_D^{-1}).
\tag{H27}
\]

The possibly reducible or nonreduced Cartier surface \(D\) is projective Gorenstein. Surface Serre duality identifies the right side with \(H^1(D,\lambda_D)^*\). This proves (H3). For \(D=0\), interpret the right side as zero. If \(R=0\), the divided term is absent.

The exact sequence (H25) retains all multiplicities even when the two divisors have shared reduced support. The full torsion line \(T\), not a replacement line on \(R\), is what permits the cancellation in (H26).

## Scope

The new global input is (H1)–(H2), followed by the exact divided restriction (H3). The argument relies on the actual nodal curve family with smooth general fiber, the actual ideal-kernel equivalence, and the connected generic curve of its transposed projection. It does not produce such a presentation for an arbitrary Calabi–Yau threefold.

The cohomological term \(w\) is the only target treated here. No bound for the mixed projective tangent degree, the remaining restriction term \(\delta\), or the full support degree follows from this note alone. The previous packets remain at their recorded scope; the new restriction theorem supplies an additional input to them.

[elkik]: https://gdz.sub.uni-goettingen.de/fulltext/PPN356556735_0047/00000151?_format=xml
[kollar-kovacs]: https://arxiv.org/html/2508.16507v2
