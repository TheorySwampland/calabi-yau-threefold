# The complete spherical move behind the coupled family

Date: 2026-10-23. Status: exact alternating-twist identities and an explicit obstruction to replacing the coupled cone by a full spherical twist. The deduction awaits independent review. It supplies a conditional strict mass reduction inside the composed orbit, but does not force descent from the optimized original point family or prove partner finiteness.

In the simple inverse-tail bundle branch, the fixed cone coupling the two first inverse twists is spherical. The composed point family is exactly the unique extension prescribed by this sphere. The map from that sphere to the first inverse-line family is generally only one part of its full evaluation: its omitted higher terms are determined by the kernel of ordinary section evaluation. Keeping those terms distinguishes a genuine alternating equivalence from a partial cone construction.

Continuation: [band-kernel geometry](general-band-kernel-geometry.md) proves that a nonzero fixed cokernel has lowest coherent cohomology sheaf \(\mathcal O_Y^{\oplus n}\) with \(n>0\). Canceling that sheaf leaves an actual complex with two coherent cohomology sheaves and phases above the original head phase. This identifies the residual extension data without proving cokernel or kernel vanishing, or mass descent below the optimized point family.

## Setup

Use the actual global spherical-tail HN setup and the [coupled band construction](general-coupled-band-selection.md), with transported stability condition \(\tau\) on the strict Calabi–Yau threefold \(Y\). Write \(O=\mathcal O_Y\), and retain
\[
A_y\longrightarrow k(y)\longrightarrow B=R[3],
\qquad \phi(A_y)=a,\quad \phi(B)=\beta,
\qquad a-1<\beta<a.
\tag{1}
\]
The inverse-tail triangle and cohomology are
\[
O\longrightarrow R\longrightarrow V[-1],
\qquad W=H^0(Y,V),\quad w=\dim W,\quad u=\operatorname{rk}V,
\qquad R\Gamma(R)=\mathbf C\oplus W[-1],
\tag{2}
\]
where this note assumes
\[
\operatorname{End}(V)=\mathbf C.
\tag{3}
\]
In particular, the spherical fixed cone of the universal map is
\[
L=\operatorname{fib}\bigl(V\longrightarrow B\otimes W^\vee\bigr)
\simeq T_B^{-1}(O[2]).
\tag{4}
\]
Define three genuine Fourier–Mukai point families:
\[
P_y=T_O^{-1}k(y),\qquad
Q_y=T_B^{-1}k(y),\qquad
M_y=T_B^{-1}T_O^{-1}k(y).
\tag{5}
\]
The established phase bounds are
\[
P_y\in\mathcal P((a-1,a)),\qquad
Q_y\in\mathcal P((\beta,a)).
\tag{6}
\]
No assertion below requires \(L\) to be stable or semistable.

## A complete alternating extension

**Proposition.** For every point \(y\),
\[
\boxed{
M_y=T_L^{-1}Q_y,
\qquad L\longrightarrow M_y\longrightarrow Q_y\longrightarrow L[1]
}
\tag{7}
\]
is the complete inverse spherical-twist triangle. Its extension class spans \(\operatorname{Ext}^1(Q_y,L)=\mathbf C\). Moreover,
\[
R\operatorname{Hom}(L,M_y)=\mathbf C.
\tag{8}
\]

Indeed, twists are unchanged by shifting the spherical object and are carried to twists by equivalences. Hence
\[
T_L=T_B^{-1}T_OT_B,
\qquad
T_L^{-1}Q_y=T_B^{-1}T_O^{-1}k(y).
\tag{9}
\]
The full inverse-twist coevaluation is determined by
\[
R\operatorname{Hom}(Q_y,L)
=R\operatorname{Hom}(k(y),O[2])
=\mathbf C[-1].
\tag{10}
\]
Thus its target is exactly \(L[1]\), proving (7). The class is nonzero because it is the universal coevaluation class; equivalently, a split triangle would decompose the simple point image \(M_y\). Calabi–Yau duality gives \(R\operatorname{Hom}(L,Q_y)=\mathbf C[-2]\). Since \(T_LL=L[-2]\), equivalence invariance then gives
\[
R\operatorname{Hom}(L,M_y)
=R\operatorname{Hom}(T_LL,Q_y)
=R\operatorname{Hom}(L[-2],Q_y)
=\mathbf C,
\]
which proves (8).

Consequently the fixed spherical object really does generate a complete equivalence move on \(Q_y\), regardless of the phase behavior of \(L\). This is stronger than merely recognizing the cone in (4) as spherical.

## The omitted term in the coupled evaluation

Assume the head has generic minimum deformation dimension, so ordinary evaluation is surjective on a dense open subset. On that subset set
\[
K_y=\ker\bigl(W\longrightarrow V_y\bigr),
\qquad k=\dim K_y=w-u.
\tag{11}
\]
The complete inverse \(B\)-twist triangle of \(P_y\) is
\[
M_y\longrightarrow P_y\longrightarrow B\otimes K_y^\vee.
\tag{12}
\]
Here \(R\operatorname{Hom}(P_y,B)=K_y\); this follows by taking the cone of \(R\Gamma(R)\to L i_y^*R\), whose degree-zero map is an isomorphism and whose degree-one map is ordinary evaluation.

**Proposition.** On this open subset,
\[
\boxed{
\operatorname{Ext}^{0,1,2}(L,P_y)
\simeq\mathbf C,\ K_y^\vee,\ W\otimes K_y^\vee,
\qquad \operatorname{Ext}^j(L,P_y)=0\ (j\notin\{0,1,2\}).
}
\tag{13}
\]
The coupled map \(L\to P_y\) spans degree zero. It is the full spherical evaluation precisely when \(k=0\).

To prove the formula, (2) and (4) give
\[
R\operatorname{Hom}(L,B)
=R\operatorname{Hom}(O[2],T_BB)
=R\operatorname{Hom}(O[2],B[-2])
=\mathbf C[-1]\oplus W[-2].
\tag{14}
\]
Apply \(R\operatorname{Hom}(L,-)\) to (12) and use (8). Its last arrow has target \(\mathbf C[1]\) and source with cohomology in degrees one and two, so it is zero in the derived category of vector spaces. This proves (13), including that the composite \(L\to M_y\to P_y\) spans degree zero.

The coupled pushout already identifies the cone of that composite as
\[
\operatorname{Cone}(L\longrightarrow P_y)
\simeq Q_y\oplus(B\otimes K_y^\vee).
\tag{15}
\]
The splitting uses that \(K_y\) is the kernel of the actual extension-evaluation map. Octahedrality for the degree-zero summand of the full evaluation now gives
\[
\boxed{
\bigl(L[-1]\otimes K_y^\vee\bigr)
\oplus\bigl(L[-2]\otimes W\otimes K_y^\vee\bigr)
\longrightarrow Q_y\oplus(B\otimes K_y^\vee)
\longrightarrow T_L(P_y).
}
\tag{16}
\]
The vector-space splittings and the resulting presentation of the first arrow need not be canonical. The cone is the actual point family
\[
T_L(P_y)=T_B^{-1}T_OT_BT_O^{-1}k(y).
\tag{17}
\]
Thus for \(k>0\), treating (15) as a full spherical twist omits \(k\) degree-one and \(wk\) degree-two evaluation directions. Their masses cannot be dropped in a comparison. If \(k=0\), all the omitted terms vanish, and the exact relation specializes to \(P_y=M_y=T_L^{-1}Q_y\) and \(T_L(P_y)=Q_y\).

There is an additional defect at a point where evaluation is not surjective. Put \(C_y=\operatorname{coker}(W\to V_y)\). Then
\[
R\operatorname{Hom}(P_y,B)=K_y\oplus C_y[-1],
\]
and the same argument yields
\[
\begin{aligned}
\operatorname{Hom}(L,P_y)&\simeq\mathbf C\oplus C_y^\vee,\\
\operatorname{Ext}^1(L,P_y)&\simeq K_y^\vee\oplus(W\otimes C_y^\vee),\\
\operatorname{Ext}^2(L,P_y)&\simeq W\otimes K_y^\vee.
\end{aligned}
\tag{18}
\]
In particular the single coupled map need not exhaust even degree zero there. Formula (16) is asserted only on the surjective-evaluation locus.

## The exact heart obstruction to mass subtraction

Let \(\mathcal H_a=\mathcal P((a-1,a])\), and let \(J,D\) be the kernel and cokernel in this heart of \(V\to B\otimes W^\vee\). Then \(\mathcal H_a^0(L)=J\), \(\mathcal H_a^1(L)=D\), and all other heart cohomology vanishes. Applying heart cohomology to (7) gives
\[
0\longrightarrow J\longrightarrow\mathcal H_a^0(M_y)
\longrightarrow Q_y\longrightarrow D
\longrightarrow\mathcal H_a^1(M_y)\longrightarrow0.
\tag{19}
\]
On the generation locus, (12) also gives
\[
0\longrightarrow\mathcal H_a^0(M_y)\longrightarrow P_y
\longrightarrow B\otimes K_y^\vee
\longrightarrow\mathcal H_a^1(M_y)\longrightarrow0.
\tag{20}
\]
Thus \(P_y\to B\otimes K_y^\vee\) is epimorphic in \(\mathcal H_a\) exactly when \(Q_y\to D\) is epimorphic there. Complete spherical coevaluation alone does not prove that condition.

A stronger phase condition does yield an actual strict move. Retain the HN cut \(H=V_{>\beta}\), \(C=V_{\le\beta}\), and let \(K\) be the kernel of the universal epimorphism \(C\to B\otimes W^\vee\) in \(\mathcal P((\beta-1,\beta])\). If
\[
K=0,
\tag{21}
\]
then \(L=H\in\mathcal P((\beta,a))\). Equation (7) and (6) put \(M_y\) in the same interval. Therefore (12) is an actual HN cut and
\[
\boxed{m(M_y)=m(P_y)-(w-u)m(B).}
\tag{22}
\]
For \(w>u\), this is strict mass descent from the first inverse-line family by a genuine equivalence. Without (21), the fixed low-phase kernel can prevent this HN separation; even (22) does not ensure that \(M_y\) has smaller mass than the original family \(k(y)\).

The remaining problem is therefore concrete. One needs a bound or vanishing statement for the actual fixed band kernel and cokernel, or a controlled comparison for the higher evaluation terms in (16). Sphericity of \(L\) by itself supplies neither. No decreasing algorithm for arbitrary alternating words, uniform partner bound, or unrestricted deformation-finiteness theorem follows here.
