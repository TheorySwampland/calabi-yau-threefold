# The residual chamber with a Fano opposite block

Date: 2026-10-16. Status: a complete deformation-finiteness argument for the residual two-plus-one chamber \(a\le b_1\), \(\beta\ge\alpha\). Together with the preceding chamber result, this covers every common ample class with \(\beta\ge\alpha\). The proof is new and has not received an independent review.

## Scope and fixed input

Use the smooth-initial-K3, smooth sequential-center, projective semistable gluing format with smooth total space and a strict Picard-one Calabi–Yau smoothing. The first block has two intersecting centers \(C_1,C_2\), blown up in that order. The opposite block has one center \(C_3\). Assume the remaining local restriction-rank pair is \((3,2)\).

Write

\[
J^2=h,\qquad H^2=g,\qquad
J+H=C_1+C_2+C_3,
\]

and suppose an actual common ample restriction is

\[
\ell=aJ-b_1C_1-b_2C_2=\alpha H-\beta C_3,
\qquad a\le b_1,\quad b_1>b_2>0,\quad \beta\ge\alpha>0.
\tag{1}
\]

The [earlier-center theorem](k3-two-plus-one-first-center.md) already bounds

\[
d=JC_1,\qquad c=C_1^2,
\]

in every coefficient chamber. We use that result and its uniform lower-pairing lemma as inputs, without repeating their calculation.

The opposite blowup is Fano, since its anticanonical class is an ample-plus-nef combination of its actual ample divisor and the original Fano polarization. Set

\[
N=H-C_3,\qquad G=N^2>0,\qquad e=HC_3,\qquad f=C_3^2.
\]

The same accepted argument gives

\[
1\le e<g,\qquad -2\le f<e,\qquad
G=g-2e+f>0.
\tag{2}
\]

Thus all opposite local data range over finite sets. The class \(N\) is an integral ample K3 polarization.

Normalize \(a=1\), and write

\[
\ell=J-pC_1-qC_2=A(H-rC_3),
\qquad p\ge1,\quad 0<q<p,\quad A>0,\quad r\ge1.
\tag{3}
\]

The target is to bound \(D=JC_2\). Once \(D\) is bounded, Hodge index bounds \(C_2^2\) and \(C_1C_2\). The common normal is \(-N\), of fixed positive square, so the standard positive-normal estimate then bounds \(JH\).

## A positive first anticanonical restriction

Suppose, for contradiction, that \(D\to\infty\). Fix \(h,g,d,c,e,f\) along a subsequence, and put

\[
M=J-C_1,\qquad \kappa=C_1C_2,\qquad B=MC_2=D-\kappa.
\]

The new [first-anticanonical reduction](k3-residual-first-anticanonical.md) shows that \(M\) is nef and big along such an escaping sequence. A short sufficient version is as follows.

From \(J\ell>0\),

\[
1\le p<\frac hd,\qquad 0<q<\frac hD.
\tag{4}
\]

Also

\[
D-p\kappa-qC_2^2=\ell C_2>0.
\]

Since \(C_2^2\ge-2\) and \(p\ge1\), this implies

\[
B=D-\kappa>-2q.
\]

The integral number \(B\) is therefore nonnegative for late terms. The identity

\[
pM=\ell+(p-1)J+qC_2
\tag{5}
\]

gives positive intersection with every irreducible curve other than \(C_2\), and \(MC_2=B\ge0\). Hence \(M\) is nef. It is nonzero, since \(JM=h-d>0\) by (4). Pairing (5) with \(M\) now gives \(M^2>0\), because \(M\ell>0\) and all other terms are nonnegative.

Consequently

\[
m=M^2=h-2d+c>0,\qquad JM=h-d>0
\tag{6}
\]

are fixed. Normal matching becomes

\[
C_2=M+N.
\tag{7}
\]

Set \(T=MN\). The fixed positive pair \(J,M\) gives uniform comparability between \(JN\) and \(MN\): choose small constants \(\epsilon,\epsilon'>0\) so that \(J-\epsilon M\) and \(M-\epsilon'J\) remain future timelike, and pair with the future timelike class \(N\). Thus

\[
T\asymp JN\asymp D\longrightarrow\infty.
\tag{8}
\]

In particular

\[
q=O(T^{-1}),\quad
C_2^2=m+G+2T=O(T),\quad
\kappa=C_1(M+N)=O(T).
\tag{9}
\]

## Two bounded positive pairings force a null endpoint

The accepted lower-pairing lemma supplies a uniform \(u>0\) such that

\[
J(H-rC_3)\ge u
\]

for every actual opposite ample class in (3). Since \(J\ell<h\), it follows that \(A<h/u\).

Moreover, \(NC_3=e-f>0\), so

\[
0<N\ell=A\bigl(G-(r-1)NC_3\bigr)\le AG\le hG/u.
\tag{10}
\]

Because \(M\) is nef and the centers are effective,

\[
0<M\ell\le MJ.
\tag{11}
\]

Write \(U=M\ell\), \(V=N\ell\). Projection to the hyperbolic plane spanned by \(M,N\), followed by negative-definite Cauchy–Schwarz, gives

\[
0<\ell^2\le
\frac{2TUV-GU^2-mV^2}{T^2-mG}
=O(T^{-1}).
\tag{12}
\]

Now put \(F_p=J-pC_1=\ell+qC_2\). Both summands on the right are future timelike. Since \(\ell C_2=U+V\) is bounded, (9) and (12) give

\[
F_p^2=\ell^2+2q\ell C_2+q^2C_2^2=O(T^{-1}).
\tag{13}
\]

Pass to a limit \(p\to p_0\). The nonzero class

\[
F=J-p_0C_1
\]

is future null. Independence of \(J,C_1\) excludes \(F=0\), and (6) excludes \(p_0=1\). Thus \(p_0>1\).

This endpoint is rational. For the first blowup tensor set

\[
\begin{aligned}
Q(p)&=h-2dp+cp^2,\\
U_0(p)&=h-dp^2,\\
V_0(p)&=2dp-(d+c)p^2,\\
W_0(p)&=h-3dp^2+(d+c)p^3.
\end{aligned}
\]

The actual tests \(L^2J>0\) and \(L^3>0\), together with (9), imply \(U_0(p_0)\ge0\) and \(W_0(p_0)\ge0\); all terms containing the later exceptional coefficient tend to zero. The identities

\[
Q=U_0-V_0,\qquad W_0=U_0-pV_0
\]

and \(Q(p_0)=0\) give

\[
0\le W_0(p_0)=(1-p_0)U_0(p_0)\le0.
\]

Therefore

\[
U_0(p_0)=V_0(p_0)=0,\qquad
\boxed{p_0=\frac{2d}{d+c}\in\mathbb Q.}
\tag{14}
\]

No classification of the corresponding pencil or first blowup is used.

## A discrete pairing prevents rescaling to zero

Set

\[
\epsilon=p_0-p,\qquad s=FC_1=\frac{FJ}{p_0}>0,
\qquad z=FN>0.
\]

The future pairing \(FF_p=\epsilon s>0\) shows \(\epsilon>0\). Since

\[
F_pN=N\ell+q(T+G)
\]

is bounded and \(C_1N>0\), the equality \(F_pN=z+\epsilon C_1N\) bounds \(z\) above. Rationality of \(F\) places \(z\) in a fixed discrete subgroup of \(\mathbb Q\); pass to a subsequence with a fixed positive \(z\).

Write

\[
\eta=\epsilon-(p_0-1)q.
\]

Using \(M=F+(p_0-1)C_1\) and \(C_2=M+N\), one gets

\[
\tau:=F\ell=s\eta-qz>0.
\tag{15}
\]

Hence \(\eta>0\). Pairing the same expression with \(N\) gives

\[
N\ell=z(1-q)-qG+\eta C_1N
\ge z-q(z+G).
\]

Thus \(N\ell\ge z/2\) for late terms. By (10),

\[
\frac{z}{2G}\le A\le\frac hu.
\tag{16}
\]

In particular the opposite coefficient cannot shrink to zero.

## Collision of the two null classes

Equations (12) and (16) force

\[
(H-rC_3)^2\longrightarrow0.
\]

The opposite data are fixed and Fano. The accepted lower-pairing argument identifies its feasible null endpoint as a rational number \(r_0>1\), and

\[
F_2=H-r_0C_3
\]

is a nonzero future null class. This follows directly from its one-center identities \(Q=U_0-V_0\), \(W_0=U_0-rV_0\); no extra enumeration is required.

The positive class \(N\), its fixed local pairings, and the fixed value \(FN=z\) bound both \(FH\) and \(FC_3\). Indeed \(F-zN/G\) lies in the negative-definite space \(N^\perp\) and has squared length \(-z^2/G\). Pairing there with the fixed projections of \(H,C_3\) gives uniform bounds. Since \(F\) has a fixed denominator, pass to a subsequence on which \(FH,FC_3\) are fixed.

As \(\epsilon,q\to0\), equation (15) gives \(F\ell\to0\). The opposite expression is

\[
F\ell=A(FH-rFC_3).
\]

Using (16) and \(r\to r_0\), this gives

\[
FF_2=0.
\tag{17}
\]

Two nonzero future null classes in a Lorentzian space with zero pairing are proportional. Therefore \(F\) belongs to the opposite restriction plane

\[
U_2=\langle H,C_3\rangle=\langle N,F\rangle.
\]

But \(F,C_1,N\) form a basis of the rank-three first restriction space, since \(J=F+p_0C_1\) and \(C_2=F+(p_0-1)C_1+N\). Rewriting the common ample class gives

\[
\ell=(1-q)F+\eta C_1-qN.
\]

Its membership in \(U_2\) forces \(\eta=0\), contrary to (15). This contradiction excludes \(D\to\infty\).

## Deformation conclusion

The later degree \(D\) is bounded. The earlier data and the opposite data were already bounded, and Hodge index now bounds \(C_2^2\) and \(C_1C_2\). The matched normal has positive square \(G\), so fixed-normal Lorentz estimates bound \(JH\). All marked local data and the gluing graph degree are therefore bounded.

The established bounded Hilbert-family, ordered-blowup, gluing-graph, and polarization argument gives finitely many smoothing deformation classes in (1). Combining this with [the preceding \(a>b_1\) theorem](k3-convex-center-gluing.md), the entire opposite-Fano range \(\beta\ge\alpha\) is now finite, without a restriction on \(a/b_1\), center genus, or intersection multiplicity.
