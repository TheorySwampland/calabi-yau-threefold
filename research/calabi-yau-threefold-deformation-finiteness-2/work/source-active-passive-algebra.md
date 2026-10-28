# The active-passive function and extension interface

Date: 2026-10-28. Status: bounded annihilator and cokernel estimates, an exact residual formula, and a reduction to two remaining cohomology terms; awaiting independent review. No uniform bound for the full function algebra is claimed in the general split-support case.

## Result

Retain the actual ideal-kernel setting and the [passive-separation theorem](source-nonreduced-passive-separation.md). At a noncommon nonflat point write

\[
S=D+R,\qquad
\mathcal A=\lambda\otimes\mathcal O_S(-S),\qquad
T=i_*\mathcal A^{-1},\qquad Q=I_C(-S),
\]
\[
0\longrightarrow T\longrightarrow M\longrightarrow Q\longrightarrow0.
\tag{1}
\]

The effective Cartier divisor \(D\) is the maximal common divisorial vanishing of the actual tangent system. It is bounded, and a general divided section is regular on \(R\), with bounded Cartier zero curve \(A_R\). The exact correction is

\[
\lambda|_R=\mathcal O_R(R+A_R+2D),\qquad
\mathcal A|_R=\mathcal O_R(A_R+D).
\tag{2}
\]

The divisor \(R\) need not be an actual transformed point support. Every use of simplicity or of the extension budget below remains on the full \(S\).

The case \(R=0\) has bounded \(S=D\) and can be omitted. Suppose \(R\ne0\), choose a general actual tangent section \(s\), and set

\[
\mathsf R=H^0(S,\mathcal O_S),\qquad n=\dim\mathsf R,
\]
\[
\mathcal L_D=\mathcal O_D(-R),\qquad
\delta=h^1(D,\mathcal L_D),\qquad
w=h^0\bigl(R,\mathcal O_R(-D-A_R)\bigr).
\tag{3}
\]

There are uniform constants \(c_0,c_1,c_2\), depending only on the bounded data, such that

\[
\boxed{
\dim\operatorname{Ann}_{\mathsf R}(s)\le c_0,\qquad
h^0(\operatorname{coker}[\mathcal O_S\xrightarrow{s}\mathcal A])\le c_1,
}
\tag{4}
\]

and

\[
\boxed{
n\le w+c_2,\qquad
\chi(\mathcal O_C)\le SC\le w+\delta+c_1+c_2+1.
}
\tag{5}
\]

The term \(w\) is \(h^0(T|_R)\), by (2). The other term measures, from above, the failure of functions on \(R\) to lift to \(S\). Neither is replaced by a component count.

There is a further necessary simplicity condition, valid without a regular tangent section on \(S\):

\[
\boxed{
H^2(S,\mathcal A)=0,\qquad
H^0\bigl(S,\mathcal O_S(2S)\otimes\lambda^{-1}\bigr)=0.
}
\tag{6}
\]

The estimates do not bound \(w\) or \(\delta\) in the remaining general case. They isolate the algebraic input that would control the residual Euler term in the [full-support numerical criterion](source-active-passive-completion.md).

## Bounded layers on the common divisor

The bounded divisor \(D\) can be filtered by its reduced prime components, repeated with their bounded coefficients. Every factor of \(\mathcal O_D(-R)\) has the form

\[
\mathcal O_P(-R-D')
\tag{7}
\]

for a reduced passive prime \(P\) and a bounded partial divisor \(D'\).

There are two cases.

* If \(P\) remains in \(R\), the divided section restricts nontrivially to \(P\). It cuts an effective Cartier curve \(A_P\) of degree at most \(HA_R\le K\). The retained Cartier-line transfer lemma bounds \(\mathcal O_P(A_P)\), and the actual \(\lambda_P\) is two-torsion. Consequently

    \[
    \mathcal O_P(R)
    =\lambda_P\otimes\mathcal O_P(-A_P-2D)
    \tag{8}
    \]

    belongs to a bounded line-bundle family. This is the [retained-passive restriction](source-active-passive-intersection.md#restriction-to-a-retained-passive-prime). Boundedness of the two-torsion line itself also follows from the retained nef-line theorem on a bounded Cartier surface with zero ample degree.

* If \(P\) was completely removed from \(R\), the divisor \(R\) does not contain \(P\). Its restriction is effective Cartier or empty, so

    \[
    \mathcal O_P(-R)\hookrightarrow\mathcal O_P.
    \tag{9}
    \]

    After the bounded twist in (7), its zeroth cohomology is therefore bounded.

There are uniformly finitely many layers, so

\[
h^0(D,\mathcal O_D(-R))\le c_0.
\tag{10}
\]

The same argument bounds \(h^0(D,\mathcal A|_D)\). Its factors are

\[
\lambda_P\otimes\mathcal O_P(-R-D-D').
\tag{11}
\]

In the retained case all the lines are bounded by (8). In the removed case, (9) injects (11) into the bounded line \(\lambda_P(-D-D')\). Thus

\[
h^0(D,\mathcal A|_D)\le c_D.
\tag{12}
\]

These statements concern zeroth cohomology. The injection (9) does not bound first cohomology, so it cannot be used to bound \(\delta\).

## The annihilator and quotient of an actual section

The actual section factors as

\[
\mathcal O_S\longrightarrow\mathcal O_R
\xrightarrow{s_R}\mathcal O_R(A_R)
\longrightarrow\mathcal A,
\tag{13}
\]

where the first arrow is restriction, \(s_R\) is regular, and the last arrow is the Cartier residual injection from passive separation. Hence

\[
\ker(\mathcal O_S\xrightarrow{s}\mathcal A)
=\mathcal O_D(-R)=\mathcal L_D.
\tag{14}
\]

This is a scheme-theoretic identity, including when \(D\) and \(R\) share a reduced prime. Taking global sections proves

\[
\operatorname{Ann}_{\mathsf R}(s)
=H^0(D,\mathcal L_D),
\tag{15}
\]

so (10) proves the first assertion in (4).

Let \(\mathcal Q_s\) denote the cokernel in (4). Quotienting the Cartier residual sequence by the image of \(s_R\) gives

\[
0\longrightarrow\mathcal O_{A_R}(A_R)
\longrightarrow\mathcal Q_s
\longrightarrow\mathcal A|_D
\longrightarrow0.
\tag{16}
\]

The bounded embedded curves \(A_R\) have a uniform ambient ideal-generation twist. Its quotient on \(R\) makes \(\mathcal O_R(q_AH-A_R)\) generated. Restrict a general nonzerodivisor to the Cohen–Macaulay curve \(A_R\); multiplication injects

\[
\mathcal O_{A_R}(A_R)\hookrightarrow\mathcal O_{A_R}(q_AH).
\tag{17}
\]

Thus the left term of (16) has uniformly bounded zeroth cohomology. Equation (12) bounds the right term, proving \(h^0(\mathcal Q_s)\le c_1\).

The quotient sheaf \(\mathcal Q_s\) itself has not been proved bounded. Its surface part can carry the unbounded negative twists excluded from the zeroth-cohomology estimate by (9).

## The remaining function term

The two exact sequences

\[
0\longrightarrow\mathcal O_R(-D)
\longrightarrow\mathcal O_S
\longrightarrow\mathcal O_D\longrightarrow0,
\]
\[
0\longrightarrow\mathcal O_R(-D-A_R)
\longrightarrow\mathcal O_R(-D)
\longrightarrow\mathcal O_{A_R}(-D)\longrightarrow0
\tag{18}
\]

give

\[
n\le
h^0(\mathcal O_D)+h^0(\mathcal O_{A_R}(-D))+w.
\tag{19}
\]

The first two terms are bounded because \(D\) and \(A_R\) are bounded. This proves the first inequality of (5). The actual line identification is

\[
T|_R
=\mathcal A^{-1}|_R
=\mathcal O_R(-A_R-D).
\tag{20}
\]

Thus the remaining term \(w\) is the number of sections of an endpoint restriction, not the function dimension of a new point-object support.

For later use, put

\[
a=h^0(\mathcal L_D),\qquad
\nu=\dim\operatorname{coker}
\bigl[H^0(\mathcal O_S)\to H^0(\mathcal O_R)\bigr].
\tag{21}
\]

The other Cartier residual sequence gives

\[
h^0(\mathcal O_R)=n-a+\nu,\qquad 0\le\nu\le\delta.
\tag{22}
\]

The exact error \(\nu\) can be smaller than \(\delta\). No surjectivity of restriction is assumed.

## Simplicity supplies a new vanishing

The torsion line \(T\) is pure of dimension two, even on the nonreduced Cartier support. Therefore

\[
\operatorname{Hom}_Y(\mathcal O_C(-S),T)=0.
\]

Applying \(\operatorname{Hom}(-,T)\) to the ideal sequence yields an injection

\[
\operatorname{Hom}_Y(\mathcal O_Y(-S),T)
\hookrightarrow\operatorname{Hom}_Y(Q,T).
\tag{23}
\]

The group on the right is zero by actual point simplicity. The left side is

\[
H^0(S,T(S))
=H^0\bigl(S,\mathcal O_S(2S)\otimes\lambda^{-1}\bigr).
\]

Serre duality on the Gorenstein surface \(S\), with \(\omega_S=\mathcal O_S(S)\), identifies it with \(H^2(S,\mathcal A)^*\). This proves (6).

The Cartier residual sequence for \(\mathcal A\),

\[
0\longrightarrow\mathcal O_R(A_R)
\longrightarrow\mathcal A
\longrightarrow\mathcal A|_D\longrightarrow0,
\tag{24}
\]

then gives the additional restriction

\[
h^0\bigl(R,\omega_R(-A_R)\bigr)
=h^2(R,\mathcal O_R(A_R))
\le h^1(D,\mathcal A|_D).
\tag{25}
\]

Also restricting \(T(S)\) to \(D\) shows directly that

\[
H^0\bigl(R,\mathcal O_R(R-D-A_R)\bigr)=0.
\tag{26}
\]

Neither (25) nor (26) identifies its left side with \(w\). In particular one cannot replace the normal line \(\mathcal O_R(R)\) by the trivial line.

## The exact residual extension formula

Let

\[
Z=C\cap S,\qquad
\mathcal J=I_C\otimes\mathcal O_S,\qquad
\mathcal K=\operatorname{Tor}^Y_1(\mathcal O_C,\mathcal O_S),
\]

and let \(Z_1\) be the pure one-dimensional quotient of \(Z\). The [mixed-duality calculation](source-mixed-residual-duality.md#the-actual-overlap-line) uses only the actual line on the overlap. It therefore remains valid with the line \(\mathcal A\), without requiring a regular zero divisor on \(S\):

\[
\mathcal K\otimes\mathcal A\simeq\omega_{Z_1}.
\tag{27}
\]

Indeed \(\lambda_C=\omega_C(2S)\) and \(\lambda_C|_Z=\lambda|_Z\) give \(\omega_C|_Z=\mathcal A(-S)|_Z\), exactly the line comparison used there. No other part of the frozen duality proof changes.

The resulting Euler identity and restricted-ideal sequence give

\[
SC=\chi(\mathcal O_{Z_1})+\chi(\mathcal O_Z\otimes\mathcal A)
=\chi(\mathcal A)-\chi(\mathcal J\otimes\mathcal A).
\tag{28}
\]

This retains the finite torsion of \(Z\). Put

\[
m=\dim\operatorname{Ext}^1_Y(Q,T),\qquad
f=\dim\operatorname{Ext}^1_Y(T,Q).
\]

The original full-support extension budget and Cartier duality are

\[
n\le m\le n+1,\qquad
f=h^0(\mathcal J\otimes\mathcal A),\qquad
m=h^1(\mathcal J\otimes\mathcal A),\qquad
h^2(\mathcal J\otimes\mathcal A)=0.
\tag{29}
\]

The last equality is dual to \(\operatorname{Hom}(Q,T)=0\). Together with (6), equation (28) becomes the exact formula

\[
\boxed{
SC=h^0(\mathcal A)-f-h^1(\mathcal A)+m.
}
\tag{30}
\]

The Kodaira–Spencer composition from [the actual tangent-lift theorem](source-nilpotent-extension-algebra.md#the-actual-tangent-section-lifts-globally) still lifts \(s\) to \(H^0(\mathcal J\otimes\mathcal A)\). Its local representative is the same determinant modulo \(hI_C\); regularity on all of \(S\) was needed there only to make its function orbit injective. Here its image in \(H^0(\mathcal A)\) contains \(\mathsf R s\), of dimension \(n-a\). Thus

\[
f\ge n-a.
\tag{31}
\]

From (16), or from \(0\to\mathcal O_R\to\mathcal A\to\mathcal Q_s\to0\), one also has

\[
h^0(\mathcal A)\le h^0(\mathcal O_R)+c_1
=n-a+\nu+c_1.
\tag{32}
\]

Combining (30)–(32) gives the useful bound with its favorable terms retained:

\[
\boxed{
SC\le m+\nu+c_1-h^1(\mathcal A)
\le n+1+\delta+c_1.
}
\tag{33}
\]

The exact residual charge is \(b_C=SC-\chi(\mathcal O_C)\in[0,b]\). Hence

\[
\chi(\mathcal O_C)
\le m+\nu+c_1-h^1(\mathcal A)-b_C
\le w+\delta+c_1+c_2+1.
\tag{34}
\]

This proves the second part of (5). The universal nef shift and \(HC\le K\) separately give the lower bounds \(SC\ge-qK\) and \(\chi(\mathcal O_C)\ge-qK-b\).

## A sharper regular-support consequence

When \(D=0\), the original section is regular on \(S\), \(a=\nu=0\), and \(\mathcal Q_s=\mathcal O_A(A)\) has \(h^0\le B_0\). Equation (33) then improves the previously recorded mixed-residual estimate to

\[
\boxed{SC\le B_0+m\le B_0+n+1.}
\tag{35}
\]

This holds for arbitrary mixed and contained residual schemes, with the same constant as the proper-intersection bound. The improvement comes from using the single Euler difference (28), so the one extension budget is counted only once. It changes no frozen note.

Together with the [full function-algebra bound](source-nonreduced-budget.md#application-to-the-actual-tangent-section), (35) gives \(SC\le B_0+B_1+1\) in the regular full-support sector. It does not remove \(w\) or \(\delta\) when a nonzero common divisor has first been divided out.

## Where the first-cohomology error can occur

For a retained passive prime, (8) bounds all cohomology of each layer in (7). For a completely removed prime, write

\[
D_P=C\cap P,\qquad M_P=\mathcal O_P(S+D_P).
\]

The residual Cartier curve \(D_P\) is bounded and \(M_P\) is generated with square zero. A layer of \(\mathcal L_D\) has the form

\[
M_P^{-1}\otimes\mathcal O_P(D_P+D-D').
\tag{36}
\]

The [passive intersection note](source-active-passive-intersection.md#the-two-branch-alternatives-on-a-passive-prime) bounds \(M_P\) in the two-source-branch and two-ordinary-branch cases. Those layers therefore have bounded first cohomology. The omitted case with one source branch in the nonflat locus and one ordinary branch retains its generated pencil line in (36).

This identifies the possible unbounded \(D\)-layer contribution to \(\delta\). It does not prove that \(w\), or the entire function dimension \(n\), can grow only in that pencil case.

## Why the weak twisted-nef assumptions alone are insufficient

There is an ambient geometric obstruction to deleting the actual algebra conditions. Let \(Y\) be a projective \(K\)-trivial threefold with a reduced reducible fiber \(F\) over a curve, and let \(D\) be one proper fiber component. Such an example is obtained from an elliptically fibered K3 surface times an elliptic curve. Fix \(D\), and for \(m\ge2\) put

\[
S_m=mF-D,\qquad R_m=mF-2D,\qquad
\lambda_m=\mathcal O_{S_m}(mF).
\tag{37}
\]

The canonical section of \(\mathcal A_m=\mathcal O_{S_m}(D)\) has common divisor \(D\), with divided zero curve empty. The line \(\lambda_m\) is nef and

\[
\lambda_m|_{R_m}=\omega_{R_m}(2D).
\]

A local base coordinate gives an injection \(\mathbf C[t]/(t^m)\hookrightarrow H^0(\mathcal O_{S_m})\), because another component still has multiplicity \(m\). Thus bounded common divisor, bounded divided curve, and the corrected nef adjoint alone do not bound the algebra.

This is not an actual kernel example. With empty residual curve its charge is \(b=0\). More directly, it violates the necessary simplicity vanishing (6):

\[
H^2(S_m,\mathcal A_m)^*
=H^0(S_m,\mathcal O_{S_m}(R_m))\ne0.
\tag{38}
\]

The canonical section of the proper subdivisor \(R_m<S_m\) remains nonzero on \(S_m\). Consequently (37) cannot support the simple extension required here, irrespective of an attempt to interpret it as an actual point object.

## Remaining input

The established facts bound the annihilator of the original tangent action and the zeroth cohomology of its quotient. Simplicity contributes (6), (25), and (26), while the actual extension budget gives the exact residual formula (30).

A uniform bound for \(w+\delta\), or a suitable estimate retaining the favorable terms in (34), would control \(\chi(\mathcal O_C)\) and the full residual correction. No such general bound is proved here. The correction \(2D\) has not been discarded, \(R\) has not been promoted to a new point-object support, and the weak ambient example is not evidence of an actual kernel counterexample.
