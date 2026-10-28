# A simple source node and residual specialization

Date: 2026-10-28. Status: new exact degeneration identity and local obstruction, awaiting independent review. The reduced-support transport statements in [source-reducible-transport.md](source-reducible-transport.md), [source-reducible-conormal.md](source-reducible-conormal.md), and the bounded generic residual statement in [source-nonreduced-branch-jet.md](source-nonreduced-branch-jet.md) are used as given. Earlier notes are unchanged.

## Scope and result

At the actual source point \(x\), let \(S\) be the full reduced Cartier divisorial fiber, \(C\) its residual lci curve, and \(A\) a regular actual tangent divisor. Let \(R\) be an integral fixed prime with \(R\not\subset C\). The original curve has a node at \(x\) over \(R\), and

\[
\lambda R=0,\qquad AR=-SR.
\tag{J1}
\]

Assume that exactly one of its two original branch components is generically contained in \(\Sigma\). It is one fixed immersed source branch \(\Gamma\), and the other branch is generically ordinary. Along the DVR normalization \(T\) of \(\Gamma\) at \(x\), let the horizontal generic divisorial closure specialize to

\[
B\le S,\qquad D=S-B.
\tag{J2}
\]

The remaining case has \(R\subset D\), possibly also \(R\subset B\). The frozen residual jet controls \(BR\), but an upper bound for \(DR\) remains necessary.

There are two exact conclusions.

* On the normalized projective parameter curve, the source-gradient degeneration along \(\Gamma\) is one elementary transform. Its quotient line is precisely the old source-gradient kernel, of degree \(-AR+\delta_R\), where \(\delta_R\) is the finite old residual correction.
* The determinant of that source gradient has source-arc order exactly one. Nevertheless the actual generic residual ideal can require division by an arbitrarily high power of the same source parameter before its flat Hilbert limit is obtained. An explicit one-nonflat-branch/one-ordinary-branch nodal model below has fixed old tangent curve and fixed generic residual curve while that residual order grows.

Thus the first cross Hessian fixes the **length in the source-arc direction** of one elementary transform, but does not by itself bound the degree of its quotient line. This note supplies no global actual-kernel counterexample and does not claim a globally realized unbounded family of such quotient lines.

## The source gradient lands in a fixed rank-two bundle

Let \(\nu:\overline R\to R\) be the normalization. The fixed branch gives

\[
\Gamma\times R\subset\mathcal Z.
\tag{J3}
\]

Shrink the source arc around its selected smooth immersed branch. Its conormal in the smooth source is a rank-two vector bundle on the DVR \(T\), hence free. Denote it by \(W_T\). Since every original incidence equation vanishes on the product in (J3), its source differential annihilates the tangent of \(\Gamma\). After pullback to \(\overline R\times T\), the actual incidence conormal therefore has a morphism

\[
\rho:\mathcal E\longrightarrow
p_T^*W_T,
\qquad \operatorname{rank}\mathcal E=2.
\tag{J4}
\]

The determinant line of \(\mathcal E\) is the inverse of the actual relative dualizing line, up to the fixed canonical trivialization of the source. Its degree on every \(\overline R\)-fiber is zero.

At the generic source point on \(\Gamma\), the original curve is smooth there for general parameter in \(R\). A nonzero gradient minor, being a section of a degree-zero line on the complete normalized curve, has no zeros. As in the frozen transport proof, \(\rho\) is an isomorphism on the whole generic \(\overline R\)-fiber.

At the special source point, \(\rho_0\) has rank one everywhere. This uses the old residual unit at the generic point of \(R\), extension of the closed rank condition, and the fact that the original fibers have nodes and never a rank-zero gradient at \(x\).

## The node forces determinant order one

Fix a point of \(\overline R\). Adapt the source coordinates to the chosen branch: locally an ordinary node can be written, after eliminating the source-normal equation, as

\[
uv=0,
\qquad \Gamma=(u=0),
\tag{J5}
\]

with the immersed source-arc parameter proportional to \(v\). Along \(\Gamma\), the two independent conormal rows have the local form of one nonvanishing row and a second row equal to the arc parameter times a nonvanishing row modulo the first. Consequently

\[
\det\rho=\tau\cdot\text{unit}
\tag{J6}
\]

at every point of \(\overline R\times\{0\}\), where \(\tau\) is a uniformizer of \(T\). This is the nonzero first source cross Hessian. The property is invariant under source-coordinate changes and conormal frames.

Rank one on the central fiber provides a unit matrix entry, and (J6) supplies the other elementary divisor. Therefore the local Smith form is

\[
\begin{pmatrix}1&0\\0&\tau\end{pmatrix}.
\tag{J7}
\]

In particular the cokernel is killed by \(\tau\) and is locally free of rank one on the normalized central curve. These local quotients glue to a line bundle \(M\), giving the exact sequence

\[
\boxed{
0\longrightarrow\mathcal E
\xrightarrow{\rho}p_T^*W_T
\longrightarrow i_*M\longrightarrow0,
}
\tag{J8}
\]

where \(i:\overline R\hookrightarrow\overline R\times T\) is the central fiber. There is no higher-length torsion in this particular source-gradient cokernel.

## The quotient line is the dangerous degree

Let \(D_R\) be the effective finite residual divisor obtained by factoring the old torsion column through the rank-one source-gradient kernel. Put \(\delta_R=\deg\nu^*D_R\). The frozen exact kernel calculation gives

\[
\ker\rho_0\simeq\nu^*\mathcal O_R(-A+D_R).
\tag{J9}
\]

Tensor (J8) with the central fiber. Its Tor term is \(M\), up to the constant one-dimensional cotangent line of the source arc. Hence

\[
0\longrightarrow M\longrightarrow\mathcal E_0
\longrightarrow W_0\otimes\mathcal O_{\overline R}
\longrightarrow M\longrightarrow0.
\tag{J10}
\]

Comparing kernels in (J9)–(J10) identifies the line degrees exactly:

\[
\boxed{\deg M=-AR+\delta_R.}
\tag{J11}
\]

Equivalently, since \(S=B+D\),

\[
DR=\deg M-BR-\delta_R.
\tag{J12}
\]

The frozen residual and cross-contact estimates bound the latter two terms at their stated scope. The remaining requirement is an **upper** bound on \(\deg M\).

The sequence (J10) exhibits \(M\) as a globally generated quotient of the constant rank-two bundle. Thus it gives \(\deg M\ge0\); this is the opposite direction from the needed upper bound.

The source cross Hessian gives a compatible geometric interpretation. Let \(P\) be the rank-two source tangent plane of the node and \(U\subset P\) the constant tangent line of \(\Gamma\). The node quadratic form is nondegenerate with target \(M^{-1}\), and contracting it with a nonzero vector of \(U\) identifies

\[
P/U\simeq M^{-1}.
\tag{J13}
\]

The other isotropic branch is therefore a subline of the trivial source tangent bundle of degree \(-\deg M\). A large quotient degree in (J11) is exactly a large negative degree of the varying ordinary-branch tangent line. Nondegeneracy of the cross Hessian does not make that branch constant.

## A simple transform can have unbounded quotient degree

The following vector-bundle construction isolates what (J6)–(J13) do and do not imply. It is not asserted to be a global actual conormal family.

Take \(\overline R=\mathbf P^1\), \(T=\operatorname{Spec}\mathbf C[[\tau]]\), and \(W_T=\mathcal O_T^2\). For every integer \(m\ge1\), the sections \(x_0^m,x_1^m\) give a surjection

\[
\mathcal O_{\mathbf P^1}^2\twoheadrightarrow
M_m=\mathcal O_{\mathbf P^1}(m).
\tag{J14}
\]

Let

\[
\mathcal E_m=
\ker\left(\mathcal O_{\mathbf P^1\times T}^2
\longrightarrow i_*M_m\right).
\tag{J15}
\]

This is a rank-two vector bundle, with trivial generic fiber, determinant vanishing order exactly one, and local Smith form (J7). Its special fiber fits

\[
0\to\mathcal O(m)\to(\mathcal E_m)_0
\to\mathcal O(-m)\to0.
\]

The extension splits because \(H^1(\mathbf P^1,\mathcal O(2m))=0\). Thus

\[
(\mathcal E_m)_0\simeq\mathcal O(m)\oplus\mathcal O(-m),
\qquad \deg M_m=m.
\tag{J16}
\]

The corresponding source-plane data can also carry the required nondegenerate binary form: take \(P=\mathcal O\oplus\mathcal O(-m)\) and the cross pairing with values in \(\mathcal O(-m)\). The first summand is the fixed branch, and the other is (J13).

Therefore trivial generic conormal, zero determinant degree, rank-one special gradient, determinant order one, and a nondegenerate source cross Hessian do not alone bound the quotient degree. A further property must select the quotient from the actual residual or point-object geometry.

## The residual saturation order is different

Here is an explicit local nodal incidence showing that the source Smith order in (J7) cannot be substituted for the residual specialization order.

Take parameter coordinates \((b,h,k)\) on \(Y=\mathbf A^3\), source coordinates \((u,v,w)\) on \(X=\mathbf A^3\), and integers \(q,N\ge2\). Define

\[
F=u-bh,\qquad
G=wv+kv+bkw^q+u^N.
\tag{J17}
\]

At the source origin, the transposed ideal is

\[
(F_0,G_0)=(bh).
\]

Thus the full support is the reduced divisor

\[
S=B+D,\qquad B=(b),\quad D=(h),
\tag{J18}
\]

and the old residual is empty. The actual first-order source gradient of \(G\) at the source origin is \(k\,dv\), so the tangent system has fixed Cartier curve

\[
A=(bh,k).
\tag{J19}
\]

The fixed prime \(R=(h,k)\) lies in the omitted component \(D\) and meets \(B\). Equations (J18)–(J19) are independent of \(q\) and \(N\).

Over \(R\), the original source curve is \(u=0,\ wv=0\), with the two smooth branches given by the \(w\)- and \(v\)-axes. Along the first branch

\[
\Gamma:\ (u,v,w)=(0,0,\tau),
\]

the transposed ideal is

\[
(bh,\tau^qbk)=b(h,\tau^qk).
\tag{J20}
\]

For \(\tau\ne0\), the full divisorial fiber is \(B\), and the full residual curve is the fixed complete intersection

\[
C_\eta=(h,k).
\tag{J21}
\]

Thus this branch is in the nonflat locus. The residual family after removing the horizontal divisor has ideal \((h,\tau^qk)\). Its flat closure is obtained by source-parameter saturation:

\[
(h,\tau^qk):\tau^\infty=(h,k).
\tag{J22}
\]

Modulo \((h)\), the second generator has exact \(\tau\)-order \(q\). No regular invertible row operation removes that order. The flat residual Hilbert limit is fixed, but the residual saturation order is arbitrarily large.

Along the other node branch, \((u,v,w)=(0,\sigma,0)\), the transposed ideal is

\[
(bh,\sigma k).
\tag{J23}
\]

For \(\sigma\ne0\), this is the pure lci curve \((bh,k)\), with no divisorial component. Thus this branch is ordinary in the local family. The model is specifically the one-nonflat-branch/one-ordinary-branch configuration.

Nevertheless the source gradients along \(R\times\Gamma\) are

\[
d_xF=du,
\qquad d_xG=\tau\,dv,
\tag{J24}
\]

so their determinant has order exactly one for every \(q\). This proves directly that the two source-parameter orders are different invariants.

## The local fibers really are nodal

Eliminate \(u=bh\) in (J17). The remaining equation is

\[
(w+k)v+bkw^q+(bh)^N=0.
\tag{J25}
\]

Because \(w^q-(-k)^q\) is divisible by \(w+k\), a polynomial change of the \(v\)-coordinate turns (J25) into

\[
(w+k)v'+(-1)^qbk^{q+1}+(bh)^N=0.
\tag{J26}
\]

Hence the original family has the standard form \(xy=\Delta\), where

\[
\Delta=-(-1)^qbk^{q+1}-(bh)^N.
\tag{J27}
\]

It is flat, and every original affine fiber is either smooth or the reduced ordinary node. The general fiber is smooth. In particular, arbitrary residual saturation order in (J22) is compatible with the exact ordinary-node Hessian, not merely with a singularity having the same tangent cone.

This model is local and nonproper. It supplies no projective strict-CY pair, no fixed genus bound for proper original fibers, no global Hilbert-map presentation, and no Fourier–Mukai full faithfulness. It is not a counterexample to the desired global bound. Its purpose is only to exclude the proposed inference from source determinant order one to bounded residual saturation order.

## What a residual selector would still need to prove

The bounded generic \(C_\eta\) has a bounded flat Hilbert limit \(Z\). When that limit has the relevant lci conormal, it supplies a bounded rank-two target along \(R\); in the general case its coherent conormal and fixed symbolic graded pieces remain bounded after the retained stratifications. The omitted support equation gives a line mapping into those data.

Neither boundedness of that target nor (J8) makes the line intrinsic. A bounded rank-two bundle admits negative sublines of arbitrarily large negative degree, and (J14)–(J16) show that the simple source elementary transform allows exactly the compensating positive quotient. The source determinant records one transverse order; (J20)–(J24) show that it does not measure the residual saturation used to obtain \(Z\).

A closing argument would therefore need an additional actual selector: for example, identification of \(\mathcal O_R(-D)\), or equivalently of the quotient \(M\) up to the already bounded corrections, with a kernel or image in a **bounded family of intrinsic maps**; or a bound on its saturation defect coming from the ordinary branch's global Hilbert map. Merely inserting the first source cross Hessian into an arbitrary conormal subline argument does not provide this.

The two-nonflat-branch case is not treated here. The remaining global one-nonflat-branch conclusion is still open in this note; the proved progress is the exact line (J11), the simple-transform structure (J8), and the separation of source-gradient order from actual residual saturation order.
