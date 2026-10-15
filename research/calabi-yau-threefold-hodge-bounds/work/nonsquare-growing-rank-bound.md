# Nonsquare growing rank bound

Status: 2026-10-16. New conditional boundedness deduction, pending separate independent review.

## Result

Let \(\varphi:E\to F\) be a map of algebraic vector bundles on \(\mathbf P^N\). Suppose its entire rank-\(r\) degeneracy scheme \(X=D_r(\varphi)\) is a smooth connected strict Calabi–Yau threefold of expected codimension. After transposing the presentation if necessary, write

\[
a=\operatorname{rk}E-r,\qquad b=\operatorname{rk}F-r,\qquad
b>a\ge3,\qquad N=ab+3.
\]

Assume that \(X\) is simply connected, that the embedding is nondegenerate and linearly normal, and that

\[
\operatorname{Pic}(X)=\mathbf Z[H],\qquad H=\mathcal O_X(1).
\]

Then

\[
\boxed{a<10^8,\qquad b<100a(a+1).}
\tag{1}
\]

Consequently the embedded threefolds in this class form a bounded family and have finitely many possible Hodge vectors. The constants are deliberately coarse.

The second inequality is the accepted [primitive flat-factor bound](nonsquare-primitive-flat-factor-bound.md). The new assertion is the absolute bound on \(a\), obtained by combining the actual residual quotient, an ambient third-Chern-character lattice, and the classical canonical-surface Castelnuovo inequality. The proof does not require ambient bundle splitting, global generation of the ambient homomorphism bundle, or a normal-bundle realization of the residual tensor quotient.

This is a theorem about the stated nonsquare determinantal subclass. It does not address smaller residual rank one, remove the geometric hypotheses, or settle boundedness for arbitrary Calabi–Yau threefolds.

## Degree interval

Set

\[
d=\int_XH^3,\qquad q=\int_Xc_2(X)H,\qquad
v=h^0(X,H)=ab+4,\qquad z=q-2d.
\]

Kodaira vanishing, Riemann–Roch, and linear normality give

\[
v=\frac d6+\frac q{12}.
\tag{2}
\]

The strict positivity \(q>0\) used in the primitive flat-factor bound gives

\[
d<6(ab+4).
\tag{3}
\]

For a general smooth \(S\in|H|\), adjunction gives \(K_S=H|_S\), and the restriction sequence gives \(p_g(S)=v-1\). The complete canonical system is very ample. Castelnuovo's inequality for a minimal surface with birational canonical map therefore gives

\[
d=K_S^2\ge3p_g(S)-7=3v-10=3ab+2.
\tag{4}
\]

The precise surface hypothesis and inequality are recalled in [Ashikaga–Konno, *Algebraic surfaces of general type with \(c_1^2=3p_g-7\)*, Introduction](https://www.jstage.jst.go.jp/article/tmj1949/42/4/42_4_517/_pdf/-char/ja). Minimality holds because \(K_S\) is ample, and its canonical map is an embedding.

Combining (2) and (4) yields the universal upper estimate

\[
\boxed{z=12v-4d\le40.}
\tag{5}
\]

No assumption \(z\ge0\) is made.

## Actual quotient and integral discriminant

Put \(t=b-a\). The [adjacent-rank bound](nonsquare-adjacent-rank-bound.md) already gives \(a\le8\) when \(t=1\) or \(2\). To prove (1), suppose henceforth that

\[
a\ge10^8,\qquad t\ge3.
\tag{6}
\]

Let

\[
U=\ker(\varphi|_X)^*,\qquad
V=\operatorname{coker}(\varphi|_X)(-H).
\]

The whole smooth expected-locus assumption ensures constant rank along \(X\), so these are vector bundles of ranks \(a,b\), and

\[
G=N_{X/\mathbf P^N}(-1)=U\otimes V
\]

is globally generated with \(c_1(G)=4H\). The actual presentation also gives

\[
\mathcal A=[F]-[E]\in K^0(\mathbf P^N),\qquad
\mathcal A|_X=[V(H)]-[U^*].
\tag{7}
\]

A general section of \(G=\operatorname{Hom}(U^*,V)\) is everywhere injective, since its first rank-drop stratum has expected codimension \(t+1\ge4\). Write \(Q\) for the rank-\(t\) quotient. Thus

\[
0\longrightarrow U^*\longrightarrow V\longrightarrow Q\longrightarrow0,
\]

\[
0\longrightarrow\operatorname{End}(U)\longrightarrow G
\longrightarrow U\otimes Q\longrightarrow0.
\tag{8}
\]

The quotient \(U\otimes Q\) is globally generated and has first Chern class \(4H\).

The [residual-gap argument](nonsquare-residual-gap-bound.md) proves from (7) that

\[
c_1(Q)=sH,\qquad c_2(Q)=\ell H^2,\qquad s,\ell\in\mathbf Z.
\]

In detail, if \(c_1(\mathcal A)=A_1H\), \(c_2(\mathcal A)=A_2H^2\), and \(c_1(V)=wH\), then

\[
c_2(Q)=\left(A_2-A_1b+\frac{b(b+1)}2+w\right)H^2.
\]

Define the signed integer \(\delta\) by

\[
\Delta(Q)=2t\,c_2(Q)-(t-1)c_1(Q)^2=\delta H^2.
\tag{9}
\]

The determinant-normalized nef estimate and the quadratic part of the residual-gap theorem give

\[
|\delta|\le\frac{16(t+1)}{a^2},\qquad
t\ge\frac{a^2}{16}-1.
\tag{10}
\]

Write \(c_1(U)=uH\), with \(u\in\mathbf Z\). The determinant of (8) gives

\[
as+tu=4.
\tag{11}
\]

Since \(\delta\equiv s^2\pmod t\), (11) implies

\[
a^2\delta=16+kt
\tag{12}
\]

for an integer \(k\). The first estimate in (10) gives

\[
|16+kt|\le16(t+1).
\]

As \(t>32\), this implies \(-16\le k\le16\). Also \(k\ne0\), since \(k=0\) would give the impossible equality \(a^2\delta=16\).

The previously proved larger-rank bound \(b<100a(a+1)\) gives

\[
|\delta|
<1600+\frac{1584}{a}+\frac{16}{a^2}
<1655.
\]

We will use the convenient weak bounds

\[
\boxed{0<|k|\le16,\qquad |\delta|\le1655.}
\tag{13}
\]

## A fixed denominator

The congruences \(kt\equiv-16\pmod a\) and \(tu\equiv4\pmod a\) imply

\[
4(k+4u)=aj
\tag{14}
\]

for an integer \(j\). Introduce rational twists

\[
U'=U(-jH/16),\qquad Q'=Q(jH/16),\qquad
\mathcal A'=\mathcal A(jH/16).
\]

These are formal rational twists for Chern-character calculations; no root line bundles are asserted to exist. Equations (11)–(14) give

\[
c_1(U')=-\frac k4H,\qquad
c_1(Q')=\frac{a\delta}{4}H.
\tag{15}
\]

Discriminants are invariant under line-bundle twists, so (9) and (12) give

\[
\operatorname{ch}_2(Q')
=\left(\frac{a^2\delta^2}{32t}-\frac{\delta}{2t}\right)H^2
=\frac{\delta k}{32}H^2.
\tag{16}
\]

Since \([V]=[Q]+[U^*]\), (7) becomes

\[
\mathcal A'|_X=[Q'(H)]+[U'^*(H)]-[U'^*].
\tag{17}
\]

For any degree-six class, its coefficient below means its integral divided by \(d\). Define the scalar

\[
\mathfrak f=
\frac{\int_X\bigl(\operatorname{ch}_3(Q')
+H\operatorname{ch}_2(U')\bigr)}d.
\]

The degree-three component of (17), using (15)–(16), gives

\[
\frac{\int_X\operatorname{ch}_3(\mathcal A'|_X)}d
=\mathfrak f+\frac{\delta k}{32}
+\frac{a\delta+k}{8}+\frac{a+t}{6}.
\tag{18}
\]

An integral ambient \(K\)-class is an integral combination of line-bundle twists. After twisting by \(j/16\), every summand has third-character coefficient

\[
\frac{(n+j/16)^3}{6}
=\frac{(16n+j)^3}{24576},
\qquad n\in\mathbf Z.
\]

The three explicit terms on the right of (18) also have denominators dividing \(24576\). Therefore

\[
\boxed{\mathfrak f\in\frac1{24576}\mathbf Z.}
\tag{19}
\]

The denominator is independent of both residual ranks.

## Smallness forces a negative discriminant

Let \(U_0,Q_0\) denote determinant-normalized rational twists and set

\[
\xi=\frac{\int_X\operatorname{ch}_2(U_0)H}{d},
\qquad
\theta=\frac{\int_X\operatorname{ch}_3(Q_0)}d.
\]

Apply the normalized factor estimates to the original globally generated tensor product \(U\otimes V\) and to the actual quotient \(U\otimes Q\). The degree-two and degree-three nef Schur estimates, as derived in the [adjacent-rank argument](nonsquare-adjacent-rank-bound.md), give

\[
|\xi|\le\frac8{(a+t)^2}\left(1+\frac1a\right)
\le\frac{16}{t^2},
\tag{20}
\]

\[
|\theta|\le\frac{32}{3a^3}
\left(1+\frac3t+\frac4{t^2}\right)
\le\frac{32}{a^3}.
\tag{21}
\]

Expanding (15) around determinant-normalized factors gives

\[
\frac{\int_XH\operatorname{ch}_2(U')}{d}
=\xi+\frac{k^2}{32a},
\]

\[
\frac{\int_X\operatorname{ch}_3(Q')}{d}
=\theta+\frac{a^3\delta^3}{384t^2}
-\frac{a\delta^2}{8t^2}.
\]

Using (12) in the second expression yields the exact identity

\[
\boxed{
\mathfrak f=
\frac{k^2(\delta+12)}{384a}
-\frac{\delta k}{24at}
-\frac{4\delta}{3at^2}
+\xi+\theta.
}
\tag{22}
\]

By (6) and (10), \(t\ge a^2/32\). Equations (13), (20)–(22) give

\[
|\mathfrak f|
\le\frac{3334}{3a}
+\frac{106016}{3a^3}
+\frac{16384}{a^4}
+\frac{6778880}{3a^5}
<\frac{1112}{a}
<\frac1{24576}.
\]

Thus (19) forces \(\mathfrak f=0\).

Since \(k\ne0\), multiplying (22) by \(384a/k^2\) now gives

\[
|\delta+12|
\le\frac{26480}{t}+\frac{847360}{t^2}
+\frac{6144a}{t^2}+\frac{12288}{a^2}.
\]

Again using \(t\ge a^2/32\),

\[
|\delta+12|
\le\frac{859648}{a^2}
+\frac{6291456}{a^3}
+\frac{867696640}{a^4}
<1.
\]

Because \(\delta\) is an integer,

\[
\boxed{\delta=-12.}
\tag{23}
\]

In particular, (12) implies \(k<0\).

## Contradiction with the canonical surface

Define the signed integral discriminant pairing

\[
p=\int_X\Delta(U)H=-2a\xi d.
\]

No semistability or sign of \(p\) is needed. The sharper first estimate in (20), together with (3), gives

\[
|p|\le\frac{16(a+1)d}{b^2}
<\frac{96(a+1)(ab+4)}{b^2}.
\tag{24}
\]

Since (10) implies \(b=a+t>a^2/16\), we obtain

\[
|p|
<1536\left(1+\frac1a\right)
+\frac{98304(a+1)}{a^4}
<1537<2000.
\tag{25}
\]

The actual normal bundle has

\[
\operatorname{ch}_2(G)=c_2(X)-2H^2.
\tag{26}
\]

On the other hand, (8) gives

\[
[G]=[\operatorname{End}(U)]+[U\otimes Q].
\]

Using (9), (11), and (12), its degree-two character is

\[
\frac{\int_X\operatorname{ch}_2(G)H}{d}
=(t+2a)\xi+\frac{16-a^2\delta}{2at}
=(t+2a)\xi-\frac{k}{2a}.
\]

Consequently (26) gives the exact relation

\[
\boxed{z=-\frac{k\,d+(t+2a)p}{2a}.}
\tag{27}
\]

Since \(k\le-1\), (25), (27), and the lower degree bound (4) imply

\[
z\ge\frac{d-2000(t+2a)}{2a}
\ge\frac{(3a-2000)t+3a^2-4000a+2}{2a}.
\]

The last expression is greater than \(t\): subtracting \(2at\) from its numerator leaves

\[
(a-2000)t+3a^2-4000a+2>0.
\]

Thus \(z>t>40\), contradicting (5). Assumption (6) is impossible. Together with the adjacent-rank result, this proves \(a<10^8\).

## Bounded family and scope

Let \(A=10^8\). Combining the new estimate with the primitive flat-factor bound gives

\[
a<A,\qquad b<100A^2,\qquad
N=ab+3<100A^3+3,
\]

\[
d<6(ab+4)<600A^3+24.
\]

Reduced subvarieties of bounded degree in projective spaces of bounded dimension form bounded embedded families; one precise reference is [Shuddhodan–Varshavsky, *The Hrushovski–Lang–Weil estimates*, Appendix A, Theorem A.2.1](https://content.algebraicgeometry.nl/2022-6/2022-6-020.pdf). The finitely many relevant Hilbert schemes, restricted to their smooth loci and stratified by connected component, give finitely many smooth proper families. Hodge numbers are constant in each such family, proving the Hodge conclusion.

Simple connectivity, the primitive Picard generator, and linear normality enter through the explicitly linked earlier bounds. The new final contradiction only uses the signed estimate (25), not semistability of \(U\). Its surface input is the classical inequality (4), with no near-Castelnuovo classification or sign assumption on \(q-2d\).

The earlier gap and flat-factor notes remain unchanged. Their previously open growing-rank branch is closed here within the stated conditional class. Smaller residual rank one remains outside this theorem.
