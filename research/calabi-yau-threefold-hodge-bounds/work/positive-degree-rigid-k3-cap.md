# An unbounded rigid K3 cap with positive normal degree

Date: 2026-10-27. Status: explicit construction and proof. This is a counterexample to a proposed bound for individual caps based only on positive normal degree against an ambient ample class. It is not a construction of a glued or smoothed Calabi–Yau threefold.

## Statement

There exist a fixed smooth projective K3 surface \(S\) and smooth rational projective threefolds \(V_m\), for arbitrarily large integers \(m\), such that

\[
S\in|-K_{V_m}|,\qquad
b_2(V_m)=h^{1,1}(V_m)=m+2,\qquad
b_3(V_m)=0.
\tag{1}
\]

For every \(m\ge10\), the normal class \(N_m=S|_S\) satisfies:

* Neither \(N_m\) nor \(-N_m\) is pseudo-effective.
* \(h^0(V_m,-kK_{V_m})=1\) for every integer \(k\ge1\); in particular the anticanonical system is rigid.
* There is an integral ample divisor \(P_m\) on \(V_m\) with \(N_m\cdot P_m|_S>0\).

Thus even rational connectedness, a smooth anticanonical K3 boundary, and positive normal degree against an ambient ample divisor do not bound an individual cap's second Betti number.

## Initial scroll

Use the convention that \(\mathbb P(\mathcal E)\) parametrizes one-dimensional quotients, and set

\[
p:W=\mathbb P_{\mathbb P^1}
\bigl(\mathcal O\oplus\mathcal O\oplus\mathcal O(2)\bigr)
\longrightarrow\mathbb P^1,
\qquad
\xi=c_1(\mathcal O_W(1)),\qquad
F=p^*[\mathrm{point}].
\tag{2}
\]

The bundle is globally generated, so \(\xi\) is nef and base point free. The relative Euler sequence gives

\[
K_W=-3\xi+p^*\bigl(K_{\mathbb P^1}+c_1(\mathcal E)\bigr)
=-3\xi.
\tag{3}
\]

The projective-bundle relation and fibre integral are \(\xi^3=2\xi^2F\) and \(\int_W\xi^2F=1\). Hence

\[
\xi^3=2,\qquad
(-K_W)^3=54.
\tag{4}
\]

The quotient convention and the projective-bundle intersection formula agree with [Stacks Project, Tag 02TV](https://stacks.math.columbia.edu/tag/02TV).

Consider the subscroll

\[
E=\mathbb P_{\mathbb P^1}(\mathcal O\oplus\mathcal O)
\simeq\mathbb P^1\times\mathbb P^1.
\]

Here the first factor is the base of \(p\), and

\[
\mathcal O_W(\xi)|_E\simeq\operatorname{pr}_2^*\mathcal O_{\mathbb P^1}(1).
\tag{5}
\]

Thus the \(\xi\)-morphism contracts each curve \(\mathbb P^1\times\{a\}\). It is enough below to use (5), without describing the image of the scroll.

## K3 boundary

A general member \(S\in|3\xi|\) is smooth by Bertini. It is connected and K3, as can be checked without an ampleness assumption on \(3\xi\).

Indeed, \(p_*\mathcal O_W=\mathcal O_{\mathbb P^1}\) and \(R^ip_*\mathcal O_W=0\) for \(i>0\), so \(H^i(W,\mathcal O_W)=0\) for \(i>0\). Applying Serre duality to

\[
0\longrightarrow\omega_W
\longrightarrow\mathcal O_W
\longrightarrow\mathcal O_S
\longrightarrow0
\]

gives \(h^0(S,\mathcal O_S)=1\) and \(h^1(S,\mathcal O_S)=0\). Adjunction gives \(K_S\simeq\mathcal O_S\). Smoothness and connectedness also imply that \(S\) is irreducible.

The restriction map

\[
H^0(W,\mathcal O_W(3\xi))
\longrightarrow
H^0(E,\operatorname{pr}_2^*\mathcal O_{\mathbb P^1}(3))
\tag{6}
\]

is surjective. To see this, use \(p_*\mathcal O_W(3\xi)=\operatorname{Sym}^3\mathcal E\); the target comes from the direct summand \(\operatorname{Sym}^3(\mathcal O\oplus\mathcal O)\). We may therefore choose the smooth \(S\) so that its restriction to \(E\) is a binary cubic with three distinct roots. Scheme-theoretically,

\[
S\cap E=R_1\sqcup R_2\sqcup R_3,
\qquad
R_i=\mathbb P^1\times\{a_i\}.
\tag{7}
\]

Set \(R=R_1\) and \(T=(3\xi)|_S\). Adjunction on the K3 surface and equations (4)–(5) give

\[
R^2=-2,\qquad
T\cdot R=0,\qquad
T^2=54.
\tag{8}
\]

In particular \(T\) is nef and big, and is not ample.

## Repeated boundary blowup

Start with \((V_0,S_0,R_0)=(W,S,R)\). Given \((V_j,S_j,R_j)\), blow up \(V_j\) along the smooth curve \(R_j\), and let \(S_{j+1}\) be the strict transform of \(S_j\). Because \(R_j\) is Cartier in \(S_j\), the induced map \(S_{j+1}\to S_j\) is an isomorphism; compare [Stacks Project, Tag 0807](https://stacks.math.columbia.edu/tag/0807). Define \(R_{j+1}\subset S_{j+1}\) to be the curve corresponding to \(R_j\) under this isomorphism.

The next centre is thus the copy of \(R\) inside the strict boundary. It is not the ambient strict transform of the previous centre, which was itself blown up. Equivalently, \(R_{j+1}\) is the intersection of \(S_{j+1}\) with the new exceptional divisor.

If \(\beta_{j+1}:V_{j+1}\to V_j\) is this blowup and \(D_{j+1}\) its exceptional divisor, then

\[
K_{V_{j+1}}=\beta_{j+1}^*K_{V_j}+D_{j+1},
\qquad
S_{j+1}=\beta_{j+1}^*S_j-D_{j+1}.
\tag{9}
\]

Thus \(S_{j+1}\in|-K_{V_{j+1}}|\). Under the identifications of all boundaries with \(S\), the exceptional divisor restricts to \(R\), so the normal class changes by subtraction of \(R\). Therefore

\[
N_m=T-mR,\qquad
(-K_{V_m})^3=N_m^2=54-2m^2.
\tag{10}
\]

Every \(V_m\) is smooth and projective, and is rational because it is birational to the projective bundle \(W\). The blowup Hodge formula for a smooth curve in a threefold is

\[
h^{p,q}(\operatorname{Bl}_C V)
=h^{p,q}(V)+h^{p-1,q-1}(C).
\tag{11}
\]

For a primary reference, see [Rao–Yang–Yang, *Dolbeault cohomologies of blowing up complex manifolds*, Main Theorem 1.1](https://arxiv.org/pdf/1712.06749#page=2). Since every centre is \(\mathbb P^1\), each blowup adds one to \(b_2=h^{1,1}\) and leaves \(b_3\) unchanged. The initial projective bundle has \(b_2(W)=2\) and \(b_3(W)=0\), proving (1). The vanishings \(h^1(\mathcal O_{V_m})=h^2(\mathcal O_{V_m})=0\) persist as well.

## Rigidity

Let \(F_S=F|_S\), the nef fibre class of \(p|_S:S\to\mathbb P^1\). Each \(R_i\) maps isomorphically to the base, and the projective-bundle calculation gives

\[
R\cdot F_S=1,\qquad
T\cdot F_S=(3\xi)^2F=9,\qquad
N_m\cdot F_S=9-m.
\tag{12}
\]

A pseudo-effective surface divisor has nonnegative intersection with every nef class. Thus \(N_m\) is not pseudo-effective for every \(m\ge10\). On the other hand,

\[
(-N_m)\cdot T=-54<0
\tag{13}
\]

for every \(m\). Since \(T\) is nef, this proves that \(-N_m\) is never pseudo-effective.

For \(m\ge10\), all positive multiples \(kN_m\) have no sections. The divisor sequences

\[
0\longrightarrow\mathcal O_{V_m}((k-1)S)
\longrightarrow\mathcal O_{V_m}(kS)
\longrightarrow\mathcal O_S(kN_m)
\longrightarrow0
\]

therefore show inductively that \(h^0(V_m,kS)=1\) for every \(k\ge1\). In particular \(-K_{V_m}\) has Iitaka dimension zero.

## Positive normal degree

Let \(\phi_m:V_m\to W\) be the composite blowup morphism and set

\[
L_m=\phi_m^*(-K_W).
\]

This divisor is nef and big, \(L_m^3=54\), and \(L_m|_S=T\). Consequently

\[
N_m\cdot L_m|_S=(T-mR)\cdot T=54.
\tag{14}
\]

Choose any integral ample divisor \(B_m\) on \(V_m\), and then choose a positive integer \(a_m\) such that

\[
54a_m+N_m\cdot B_m|_S>0.
\]

The integral divisor

\[
P_m=a_mL_m+B_m
\tag{15}
\]

is ample because it is the sum of an ample divisor and a nef divisor. Equation (14) gives \(N_m\cdot P_m|_S>0\). Equivalently, \(L_m+\varepsilon B_m\) is ample and has positive normal degree for every sufficiently small positive rational \(\varepsilon\).

## Consequence for the cap argument

The sequence disproves any proposed uniform individual-cap bound whose hypotheses consist only of rational connectedness, a smooth anticanonical K3 boundary, and positive normal degree against some ambient ample class. The boundary surface is even fixed throughout the sequence.

It does not contradict [the nef-normal cap bound](nef-isotropic-k3-cap-bound.md): the normal \(N_m\) is not pseudo-effective, hence not nef, for \(m\ge10\). It also lies outside [the big-cap boundedness theorem](cap-boundedness.md), since all positive anticanonical multiples are rigid.

No opposite-normal cap, normal matching, compatible projective gluing, semistable total space, or smoothing is supplied. Any bound for a full degeneration must use additional global compatibility; positivity at one cap alone cannot provide the needed bound on repeated rational boundary blowups.
