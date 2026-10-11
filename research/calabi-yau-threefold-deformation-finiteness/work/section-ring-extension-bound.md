# A bound on the Fano unprojection mechanism

## Result and scope

The degree-one unprojection method used in [section-ring-continuation.md](section-ring-continuation.md) produces a fourfold \(Y\) with
\[
-K_Y=\mathcal O_Y(1),\qquad X\in|\mathcal O_Y(1)|,
\]
where \(X\) is the smooth Calabi–Yau threefold. If the fourfold has canonical singularities, its anticanonical volume is uniformly bounded. Consequently this version of the method cannot produce the entire sequence
\[
H^3=210+42r,\qquad c_2(X)H=12,\qquad r\ge0.
\tag{1}
\]
This conclusion does not require a Picard-number assumption. It concerns the fourfold extension, and does not prove that the Stanley–Reisner threefolds in (1) are nonsmoothable.

There is a stronger obstruction under additional hypotheses. If \(Y\) is also \(\mathbf Q\)-factorial, has Picard number one, and is smooth in codimension two, then
\[
H^3<4c_2(X)H.
\tag{2}
\]
Thus none of the numerical targets (1) admits such an extension. These additional hypotheses are not asserted for an arbitrary smoothing of the candidate rings.

The degree-26 fourfold constructed in the preceding note has a terminal singularity at its unprojection vertex. The proof below establishes this directly; the finite-field computation is not used.

## The unprojection vertex

Consider a standard graded Gorenstein ring \(R=P/I\) of dimension five, where every variable of the polynomial ring \(P\) has degree one. Let \(J\subset R\) be a height-one homogeneous ideal whose quotient is a Gorenstein domain, and suppose that
\[
a(R)=-1,\qquad a(R/J)=-2.
\]
Choose a degree-one Kustin–Miller generator \(\phi:J\to R\), and form
\[
S=R[T]/(Tf-\phi(f):f\in J),\qquad \deg T=1.
\tag{3}
\]
Assume that \(Y=\operatorname{Proj}S\) is an integral fourfold, smooth away from the point \(P_T\), and that
\[
D=\operatorname{Proj}(R/J)
\]
is a smooth integral threefold with \(\omega_D\cong\mathcal O_D(-2)\).

Let \(\widetilde J\subset P\) be the inverse image of \(J\). On the chart \(T=1\), the equations at \(P_T\) include
\[
f-\widetilde\phi(f),
\]
where the two homogeneous terms have degrees \(\deg f\) and \(\deg f+1\). Their lowest-degree terms generate \(\widetilde J\), so the maximal-ideal tangent-cone ideal contains \(\widetilde J\). Both the local ring of \(Y\) at \(P_T\) and its associated graded ring have dimension four. Since \(P/\widetilde J\) is a four-dimensional domain, a strict enlargement of \(\widetilde J\) would lower that dimension. Therefore
\[
\operatorname{gr}_{\mathfrak m}\mathcal O_{Y,P_T}
\cong R/J.
\tag{4}
\]

Blow up \(P_T\). Its exceptional divisor is exactly \(D\), with normal bundle \(\mathcal O_D(-1)\). The blowup is smooth along \(D\): its exceptional divisor is Cartier and smooth, and a local defining equation is a nonzerodivisor, so regularity of the quotient implies regularity of the local ring. Outside \(D\) the blowup is isomorphic to the smooth part of \(Y\). Thus this single blowup is a resolution.

The Gorenstein fourfold \(Y\) is \(S_2\) and smooth in codimension one, hence normal. The unprojection canonical-module formula gives \(a(S)=a(R)=-1\), so \(\omega_Y\cong\mathcal O_Y(-1)\). Write
\[
K_{\widetilde Y}=\pi^*K_Y+aD.
\]
Adjunction on the exceptional divisor gives
\[
K_D=(K_{\widetilde Y}+D)|_D
=(a+1)D|_D=-(a+1)H_D.
\]
As \(K_D=-2H_D\), the discrepancy is \(a=1\). The resolution has a smooth exceptional divisor with positive discrepancy; hence \(P_T\) is terminal.

For the degree-26 construction, the hypotheses were proved with \(D=V_5\). Its fourfold is therefore terminal and Gorenstein, and its degree \(26\) is its anticanonical volume.

The lemma applies equally to any future step satisfying the same smooth-center and smooth-complement hypotheses. It does not classify the vertex when its center is reducible, nonnormal, or singular; those cases need their own analysis.

## General canonical bound

[Birkar, Theorem 1.1](https://arxiv.org/html/2205.05288#S1) bounds \((-K_Y)^4\) for every canonical Fano fourfold over characteristic zero. No \(\mathbf Q\)-factoriality or Picard-number condition is imposed. An explicit bound from that theorem is
\[
(-K_Y)^4\le B_4,
\qquad
B_4=(104\mu_3+8)^4,
\]
where
\[
\mu_3=840^2(12\mu_2+6)^3,
\qquad \mu_2=192\cdot2^{512}.
\tag{5}
\]
The numerical size of this bound is immaterial to the present argument.

If \(X\in|-K_Y|\) is a smooth hyperplane section and \(H=\mathcal O_X(1)\), then
\[
H^3=\mathcal O_Y(1)^4=(-K_Y)^4.
\tag{6}
\]
Combining (1), (5), and (6) gives
\[
r\le\left\lfloor\frac{B_4-210}{42}\right\rfloor.
\]
Thus any construction realizing unbounded \(r\) as ordinary hyperplane sections of Gorenstein fourfolds with \(a=-1\) must eventually leave the canonical class of fourfolds. In particular an indefinite repetition of the smooth-center, smooth-complement lemma above cannot work.

This is a bound on the chosen mechanism. A fourfold with an isolated noncanonical point may still possess a smooth hyperplane section avoiding that point. Canonical boundedness gives no bound for such a fourfold, and does not rule out a different projective smoothing construction without an extension.

## Picard-number-one Chern bound

[Liu–Liu, Theorem 1.1](https://arxiv.org/html/2308.10440#S1) proves
\[
c_1(Y)^4<4c_2(Y)c_1(Y)^2
\tag{7}
\]
for a \(\mathbf Q\)-factorial canonical Fano fourfold with \(\rho(Y)=1\) that is smooth in codimension two. Suppose, in addition, that a smooth anticanonical divisor \(X\) avoids the singular locus of \(Y\). Along \(X\), the normal sequence is an exact sequence of vector bundles
\[
0\longrightarrow T_X\longrightarrow T_Y|_X
\longrightarrow\mathcal O_X(H)\longrightarrow0.
\]
Since \(c_1(T_X)=0\), it follows that
\[
c_2(T_Y)|_X=c_2(T_X).
\]
Putting \(A=-K_Y\) and \(H=A|_X\), intersection with \(X\) gives
\[
c_2(Y)A^2=c_2(X)H,
\qquad A^4=H^3.
\tag{8}
\]
Equations (7)–(8) prove (2). The targets (1) would require simultaneously \(210+42r<48\), which is impossible even for \(r=0\).

The point of this separate bound is its scope: it excludes every target in (1) within this Picard-number-one canonical Fano subclass, rather than only excluding an unbounded tail. It does not supply the \(\mathbf Q\)-factoriality or Picard-number-one hypothesis, and neither hypothesis may be transferred from a hoped-for threefold smoothing without an argument.

## Continuation implication

The [whole-block algebra](section-ring-block.md) has a numerically compatible route: a cubic stacking center followed by cyclic centers of degrees \(4,5,6,7,8,9\) increases the degree by \(42\) and the number of degree-one coordinates by seven. Its Riemann–Roch quantity \(12h^0(H)-2H^3\) is unchanged. This arithmetic therefore does not obstruct adding a \(C_{11}\) block.

The obstruction above concerns the geometry needed to make those presentations smooth. Preserving smooth centers with \(-K_D=2H_D\) and resolving every other singularity produces canonical Fano extensions, a bounded class. An infinite construction would have to retain a noncanonical point outside the chosen threefold section, or abandon this extension method. Whether the exact Stanley–Reisner centers and Hom maps allow either alternative remains open.

For a smooth fiber whose very ample class generates its free Picard group, the separate [nonextendability argument](rank-one-nonextendability.md) is stronger: the targets (1) admit no nonconical projective fourfold extension at all, even with noncanonical singularities. The canonical bound here remains useful without that Picard-group assumption. Neither argument rules out a smoothing of the threefold on which the chosen fourfold extension is lost.

All assertions in this note are theoretical. No new computer-algebra computation was run.
