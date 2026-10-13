# Cremona crepant cubic invariant

Research date: 2026-10-13. This note computes the Euler characteristic of the smooth strict Calabi–Yau threefold obtained by the two ambient blowups in [cremona-cubic-crepant-repair.md](cremona-cubic-crepant-repair.md). The calculation gives

\[
\boxed{\chi(X)=-60,\qquad h^{2,1}(X)-h^{1,1}(X)=30.}
\tag{1}
\]

The derivation is complete subject to the smoothness and crepancy established in that construction, and is pending independent review. It does not determine either Hodge number separately. In particular, the anticanonical Chern number of the initial ambient fourfold is used only as an intermediate algebraic expression, not as the Euler characteristic of its singular cubic.

## Ambient convention

Let $S$ be the degree-five del Pezzo surface used in the construction, and put

\[
A=H-2E_2,\qquad B=H'+E_2,\qquad C=A+B=-K_S.
\]

The relevant intersections are

\[
A^2=-3,\qquad B^2=0,\qquad A\cdot B=4,\qquad C^2=5,
\qquad \int_Sc_2(S)=7.
\tag{2}
\]

For the quotient-convention projective bundle

\[
\pi\colon W=\mathbb P_S(\mathcal O\oplus\mathcal O(A)\oplus\mathcal O(B))\longrightarrow S,
\qquad \xi=c_1(\mathcal O_W(1)),
\]

the coordinate divisors $x_0=0$ and $x_B=0$ have respective classes $\xi$ and $\xi-B$. Their intersection is the quotient-$A$ section $S_A$. The relation and pushforward identities are

\[
\xi(\xi-A)(\xi-B)=0,
\qquad \pi_*\xi^2=1,\qquad \pi_*\xi^3=C,
\qquad \pi_*\xi^4=C^2-AB.
\tag{3}
\]

All classes from $S$ are implicitly pulled back when used on $W$.

## Initial Chern number

The relative Euler sequence gives

\[
c(TW)=\pi^*c(TS)(1+\xi)(1+\xi-A)(1+\xi-B).
\]

Consequently

\[
\begin{aligned}
c_1(W)&=3\xi,\\
c_2(W)&=3\xi^2+C\xi+c_2(S)-C^2+AB,\\
c_3(W)&=\xi^3+2C\xi^2+
\bigl(3c_2(S)-2C^2+AB\bigr)\xi.
\end{aligned}
\tag{4}
\]

For any smooth fourfold $Y$, write $L=c_1(Y)$ and define its anticanonical Chern number by

\[
\mathcal E(Y)=\int_Y\bigl(Lc_3(Y)-L^2c_2(Y)\bigr).
\tag{5}
\]

If an anticanonical hypersurface $Q\subset Y$ is smooth, adjunction and Chern–Gauss–Bonnet give $\chi(Q)=\mathcal E(Y)$. Definition (5) also makes sense when the anticanonical system has no smooth member; in that case this equality is not being asserted.

Substitution of (4), followed by (3), gives

\[
\begin{aligned}
\mathcal E(W)
&=\int_W\left[-24\xi^4-3C\xi^3+
\bigl(3C^2-6AB\bigr)\xi^2\right]\\
&=\int_S\left(-24C^2+18AB\right)\\
&=-48.
\end{aligned}
\tag{6}
\]

The cancellation of $c_2(S)$ follows directly from the anticanonical expression (5).

## Blowup formula

Let $f\colon \widetilde Y\to Y$ be the blowup of a smooth fourfold along the transverse intersection of two smooth divisors with classes $P,Q$, and let $E$ be its exceptional divisor. Write $L=c_1(Y)$, so that $c_1(\widetilde Y)=L-E$. The blowup Chern formula is [Aluffi, *Chern classes of blow-ups*, Lemma 1.3](https://www.math.fsu.edu/~aluffi/archive/paper348.pdf):

\[
c(T\widetilde Y)=f^*c(TY)
\frac{(1+E)(1+P-E)(1+Q-E)}{(1+P)(1+Q)}.
\tag{7}
\]

Its components needed here are

\[
\begin{aligned}
c_2(\widetilde Y)&=c_2(Y)-LE+E(P+Q)-E^2,\\
c_3(\widetilde Y)&=c_3(Y)-c_2(Y)E+
L\bigl(E(P+Q)-E^2\bigr)+E^3-E(P^2+Q^2).
\end{aligned}
\tag{8}
\]

The exceptional pushforward identities are

\[
\begin{aligned}
f_*E&=0,\\
f_*E^2&=-PQ,\\
f_*E^3&=-PQ(P+Q),\\
f_*E^4&=-PQ(P^2+PQ+Q^2).
\end{aligned}
\tag{9}
\]

Inserting (8) into (5), with $L-E$ in place of $L$, and applying (9) yields the useful identity

\[
\boxed{\mathcal E(\widetilde Y)-\mathcal E(Y)
=2\int_Y PQ(L-P)(L-Q)
=2\int_{P\cap Q}(L-P)(L-Q).}
\tag{10}
\]

An anticanonical hypersurface containing the centre with multiplicity one has anticanonical strict transform. Thus (10) can be applied successively to the two ambient blowups, even though the first two hypersurfaces are singular.

## First centre

The first blowup centre is $S_A=(x_0=x_B=0)$, so

\[
P=\xi,\qquad Q=\xi-B,\qquad L=3\xi.
\]

Since $\xi|_{S_A}=A$, the restricted classes are

\[
P|_{S_A}=A,\qquad Q|_{S_A}=A-B,
\qquad L|_{S_A}=3A.
\]

Equation (10) gives

\[
\begin{aligned}
\mathcal E(W_1)-\mathcal E(W)
&=2\int_S(2A)(2A+B)\\
&=8A^2+4AB=-8.
\end{aligned}
\tag{11}
\]

Write $E$ for the first exceptional divisor. The anticanonical class on $W_1$ is $L_1=3\xi-E$.

## Second centre

The second centre is the smooth section

\[
Z=E\cap(\xi-B-E)\simeq S.
\tag{12}
\]

To identify the restrictions, use normal coordinates $u=x_0/x_A$ and $v=x_B/x_A$ near $S_A$. The normal bundle of $S_A$ is $\mathcal O_S(A)\oplus\mathcal O_S(A-B)$. In the first blowup chart $v=uw$, the second centre is $u=w=0$, namely the exceptional section corresponding to the normal-direction line $\mathcal O_S(A)$. Since the first exceptional divisor restricts as the tautological normal-direction line, $E|_Z=A$. Equivalently, the normal coordinate $w=v/u$ has line-bundle class $-B$.

The two centre-divisor classes and the anticanonical class therefore restrict as

\[
E|_Z=A,\qquad (\xi-B-E)|_Z=-B,
\qquad L_1|_Z=2A.
\tag{13}
\]

Applying (10) once more gives

\[
\begin{aligned}
\mathcal E(W_2)-\mathcal E(W_1)
&=2\int_S A(2A+B)\\
&=4A^2+2AB=-4.
\end{aligned}
\tag{14}
\]

## Result and scope

The strict transform $X\subset W_2$ is smooth and anticanonical by the local resolution in [cremona-cubic-crepant-repair.md](cremona-cubic-crepant-repair.md). Hence (6), (11), and (14) imply

\[
\chi(X)=\mathcal E(W_2)=-48-8-4=-60.
\tag{15}
\]

For the strict Calabi–Yau threefold $X$, the identity $\chi(X)=2(h^{1,1}(X)-h^{2,1}(X))$ proves (1). A determination of its Picard rank, including possible additional divisor classes arising from the fibration, remains necessary before assigning individual Hodge numbers. This single finite construction does not establish or refute uniform boundedness of Hodge numbers.
