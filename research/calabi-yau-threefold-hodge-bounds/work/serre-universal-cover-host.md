# Universal cover host for a two-block Schoen successor

Research date: 2026-10-14. Status: new result, pending independent mathematical review. This note refines the canonical two-block incidence construction in [schoen-two-block-host.md](schoen-two-block-host.md). It gives every such incidence a uniform description as a base change of a generically finite projection of a smooth weak del Pezzo variety, together with an explicit branch-cycle bound. It does not establish closure under subsequent Calabi–Yau flops or small transitions.

## Result

Let $B$ be a smooth del Pezzo surface of degree $b$, and let $E$ be one of the rank-two Serre bundles used in the two-block construction. Write

\[
\det E=-K_B,\qquad c_2(E)=m,\qquad r=b-m,
\qquad 2\leq m,r,\quad b\leq9.
\tag{1}
\]

Thus $E$ is globally generated, $h^0(E)=r+2$, and $H^i(B,E)=0$ for $i>0$. Put $V=H^0(B,E)$ and define the evaluation kernel by

\[
0\longrightarrow K\longrightarrow V\otimes\mathcal O_B
\longrightarrow E\longrightarrow0.
\tag{2}
\]

There is a smooth projective variety

\[
U_E=\mathbf P_B(K^*),\qquad \eta=c_1\bigl(\mathcal O_{U_E}(1)\bigr),
\tag{3}
\]

where projective bundles use the quotient convention. Its tautological map to the projective space of lines in $V$ has the universal description

\[
q:U_E=\{([s],z)\in\mathbf P(V)\times B:s(z)=0\}
\longrightarrow\mathbf P(V).
\tag{4}
\]

The map $q$ is surjective and generically finite of degree $m$. Its numerical data are

\[
\begin{gathered}
\dim U_E=r+1,\qquad -K_{U_E}=r\eta,
\qquad \eta^{r+1}=m,\\
h^0(U_E,\eta)=b,\qquad q^*\mathcal O_{\mathbf P(V)}(1)=\mathcal O_{U_E}(1).
\end{gathered}
\tag{5}
\]

In particular $U_E$ is smooth weak Fano with anticanonical index presentation $-K_{U_E}=(\dim U_E-1)\eta$. The word “presentation” avoids asserting that this displayed index is the maximal divisibility of $-K_{U_E}$.

Let $A$ have degree $a=a_1+a_2$ and let $E_A$ be a second such bundle, with $c_2(E_A)=a_2$. Write

\[
M=\mathbf P_A(E_A),\qquad \xi=c_1\bigl(\mathcal O_M(1)\bigr).
\]

For a general tensor $\phi\in H^0(E_A)\otimes H^0(E)$, the canonical two-block incidence threefold has the scheme-theoretic presentation

\[
Y_\phi=M\times_{\mathbf P(V)}U_E.
\tag{6}
\]

Here $\alpha_\phi:M\to\mathbf P(V)$ is the morphism given by contracting $\phi$ with the tautological quotient of $E_A$, and $\alpha_\phi^*\mathcal O(1)=\mathcal O_M(\xi)$. Thus the projection

\[
p:Y_\phi\longrightarrow M
\tag{7}
\]

is generically finite of degree $m\leq7$. The smooth weak Fano threefold $M$ satisfies

\[
-K_M=2\xi,\qquad \xi^3=a_1\leq7.
\tag{8}
\]

If $R_p$ denotes the effective Jacobian ramification divisor and $\operatorname{Br}(p)=p_*R_p$ its branch cycle, then

\[
R_p\sim2p^*\xi,
\qquad \operatorname{Br}(p)\sim2m\xi.
\tag{9}
\]

The branch cycle includes ramification multiplicities; it is not asserted to be reduced. The analogous universal branch cycle of $q$ has degree $2m$ in $\mathbf P(V)$.

These conclusions apply to all canonical two-block incidence representatives in the at most 676 ordered construction types of the preceding note. Arbitrary extra initial section flops need not preserve the displayed morphism (7), although they preserve the function field and hence its generically finite rational map to $M$.

## Evaluation geometry

The exact sequence (2) gives

\[
\operatorname{rk}K=r,\qquad c_1(K)=K_B,
\qquad c_2(K)=c_1(E)^2-c_2(E)=b-m=r.
\tag{10}
\]

Dualizing shows that $K^*$ is globally generated, with

\[
\det K^*=-K_B,\qquad c_2(K^*)=r.
\]

A one-dimensional quotient of $K_z^*$ is equivalently a line in $K_z\subset V$, which proves (4), including its scheme structure. A general section of the globally generated bundle $E$ vanishes transversely in $c_2(E)=m$ reduced points. Hence $q$ is dominant, generically finite of degree $m$, and surjective because it is proper.

The canonical bundle formula for a rank-$r$ projective bundle gives

\[
K_{U_E}=-r\eta+\pi^*(K_B+\det K^*)=-r\eta.
\]

Its projective-bundle intersection formula gives

\[
\int_{U_E}\eta^{r+1}
=\int_B\bigl(c_1(K^*)^2-c_2(K^*)\bigr)=b-r=m.
\tag{11}
\]

Since $\eta$ is globally generated and has positive top self-intersection, it is nef and big. This proves the weak Fano assertion directly.

To compute the full space of tautological sections, first observe that $H^0(E^*)=0$. A nonzero map $E\to\mathcal O_B$ would be surjective: composing with generating global sections of $E$ gives constants, at least one of which is nonzero. Such a section splits the map, forcing $E\simeq\mathcal O_B\oplus(-K_B)$ and $c_2(E)=0$, contrary to (1). Since $E$ has rank two and determinant $-K_B$, there is an isomorphism $E\otimes K_B\simeq E^*$. Serre duality therefore gives $H^2(E^*)=0$ as well. Riemann–Roch yields

\[
\chi(E^*)=2-m,\qquad h^1(E^*)=m-2.
\tag{12}
\]

The dual evaluation sequence consequently gives

\[
0\longrightarrow V^*\longrightarrow H^0(K^*)
\longrightarrow H^1(E^*)\longrightarrow0,
\]

so $h^0(K^*)=(r+2)+(m-2)=b$. Also $H^i(K^*)=0$ for $i>0$. Thus $q$ is induced by the specified $(r+2)$-dimensional subspace $V^*\subset H^0(K^*)$ of the complete tautological system. For $m\geq3$, it is the restriction of linear projection from a center of dimension $m-3$ in $\mathbf P^{b-1}$, composed with the complete tautological morphism. The center avoids the image because the subspace $V^*$ generates $K^*$. For $m=2$, the specified system is already complete. No assertion that the complete tautological morphism is an embedding or birational is needed.

The relationship between del Pezzo bundles and higher-dimensional varieties with $-K=(\dim-1)H$ also appears in [Kuznetsov–Prokhorov, *On higher-dimensional del Pezzo varieties*, §4](https://arxiv.org/abs/2206.01549). Their more restrictive hypotheses for an almost del Pezzo variety must be checked before applying their classification. The preceding argument uses only the evaluation sequence and projective-bundle formulas; it does not invoke that classification or assume the anticanonical morphism is small.

## Base change

Set $W=H^0(A,E_A)$. Global generation gives the tautological morphism

\[
j:M\longrightarrow\mathbf P(W^*),\qquad j^*\mathcal O(1)=\mathcal O_M(\xi),
\]

where $\mathbf P(W^*)$ again parametrizes lines. The tensor $\phi\in W\otimes V$ is a linear map $W^*\to V$. Its composition with $j$ defines $\alpha_\phi$ unless the image of $j$ meets the projectivized kernel.

For a general $\phi$ there is no such intersection. Indeed, $\dim j(M)\leq3$ and $\dim V=r+2\geq4$. If $\dim W\leq\dim V$, the general linear map is injective. Otherwise its projectivized kernel is a general linear subspace of codimension $\dim V\geq4$, and hence avoids $j(M)$. Thus $\alpha_\phi$ is a morphism and $\alpha_\phi^*\mathcal O(1)=\mathcal O_M(\xi)$.

At $x\in M$, contraction with its tautological quotient yields a nonzero section of $E$, defined up to scale. The defining equation for the two-block incidence is exactly that this section vanish at $z\in B$. This is the universal equation in (4), proving (6) scheme-theoretically.

There is a dense open subset of $\mathbf P(V)$ over which $q$ has $m$ distinct points. For general $\phi$, the image of $\alpha_\phi$ is not contained in its complement: at any fixed $x\in M$, contraction of $\phi$ ranges surjectively over $V$. Therefore the generic fiber of $p$ consists of $m$ points. Smoothness and connectedness of general $Y_\phi$, and $K_{Y_\phi}=0$, follow from the original globally generated incidence construction. This proves (7). Formula (8) follows from

\[
K_M=-2\xi+\pi_A^*(K_A+\det E_A)=-2\xi,
\qquad \xi^3=a-c_2(E_A)=a_1.
\]

The map $p$ can have positive-dimensional special fibers. Its Stein factorization therefore has the form $Y_\phi\to\overline Y_\phi\to M$, with the second map finite of degree $m$. Neither smoothness of $\overline Y_\phi$ nor smallness of the first map is asserted here.

## Branch calculation

For a generically finite morphism $f:T\to S$ between smooth varieties of the same dimension in characteristic zero, the determinant of the differential is a nonzero section of $K_T\otimes f^*K_S^{-1}$. Its effective divisor is the Jacobian ramification divisor, including exceptional divisors if they occur.

Apply this first to $q$. Since $\dim\mathbf P(V)=r+1$,

\[
R_q\sim K_{U_E}-q^*K_{\mathbf P(V)}
=-r\eta+(r+2)\eta=2\eta.
\tag{13}
\]

Pushing forward and using $q_*q^*H=mH$ gives

\[
q_*R_q\sim2mH.
\tag{14}
\]

Exceptional components whose images have codimension at least two contribute zero to this pushed-forward divisor. Thus (14) is also the branch cycle, with ramification multiplicities, of the finite extension in the Stein factorization.

For $p$, use $K_{Y_\phi}=0$ and (8). The same calculation gives

\[
R_p\sim2p^*\xi,\qquad p_*R_p\sim2m\xi,
\]

which is (9). Pushforward preserves the stated linear equivalence because the pushforward of a principal divisor under a generically finite proper map is the divisor of the field norm. In particular the cycle bound does not require $p$ itself to be finite, or require a separate transversality argument for pulling back the universal branch hypersurface.

The degree-two instance gives the familiar double-cover geometry over $M$ with branch class $4\xi=-2K_M$. Degree three permits spectral triple covers. Degrees four through seven are general finite field extensions in this argument; a deck group or Galois presentation is not supplied.

## Scope of the remaining problem

The uniform construction replaces the rank-two incidence presentation by a concrete projection and base-change diagram with

\[
2\leq\deg p\leq7,\qquad \xi^3\leq7,
\qquad \operatorname{Br}(p)\sim2(\deg p)\xi.
\]

The complete tautological system of the universal host has at most nine sections, and its dimension is at most eight. These are actual geometric restrictions on all canonical two-block families, not bounds inferred from ambient Mori dream spaces.

Nevertheless they do not yet prove finiteness of all later branches. A Calabi–Yau flop need not extend to a modification of $M$ or $U_E$, and a subsequent small contraction can destroy the generically finite morphism while retaining only a rational function-field presentation. Moreover a general degree-$m$ extension with $m>2$ is not a quotient by a finite deck group. A result for finite group quotients therefore cannot be applied to all these covers merely from the bound $m\leq7$.

An all-branch theorem would need either a classification of the Calabi–Yau chambers compatible with (6), or a proof that every additional chamber and its contraction/smoothing still admits a bounded model of this form. Neither follows from the calculations above. Three-block and four-block successors also require additional labelled incidence data, as opposed to simply increasing the rank in (2).
