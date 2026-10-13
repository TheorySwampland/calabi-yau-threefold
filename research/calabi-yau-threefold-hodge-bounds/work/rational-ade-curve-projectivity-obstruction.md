# Rational ADE curve projectivity obstruction

Date: 2026-10-14.

Status: an explicit construction with a complete argument, pending independent review. This is a local-to-global obstruction example, not a counterexample to the residual case with a nonzero nef nonbig divisor.

## Statement

There exists a projective, $\mathbb Q$-factorial canonical threefold $Y$ with $K_Y\simeq\mathcal O_Y$ and a smooth projective crepant resolution such that:

* $\operatorname{Sing}Y$ contains a smooth rational curve $C$, with transverse $A_1$ singularity at every point of $C$.
* The smooth double cover near $C$ has normal bundle $\mathcal O_{\mathbb P^1}(-1)^{\oplus2}$ along its fixed curve.
* Every nonzero effective $\mathbb Q$-Cartier divisor $B$ on $Y$ satisfies $B\cdot C>0$.
* $Y$ has no nontrivial birational contraction to a projective target, hence no small contraction to a projective target; in particular, it has no actual small Mori contraction.

Thus rationality of the singular curve and negative transverse normal data do not by themselves provide a global effective divisor negative on that curve.

## Construction

Use homogeneous coordinates $[s:t:u:v:w]$ on $\mathbb P^4$ and the involution

\[
\iota[s:t:u:v:w]=[-s:-t:u:v:w].
\]

Its fixed locus is the disjoint union of

\[
L=\{u=v=w=0\}\simeq\mathbb P^1,
\qquad
P=\{s=t=0\}\simeq\mathbb P^2.
\]

Take the invariant quintic $X=\{F=0\}$ with

\[
F=u^5+v^5+w^5+s^4u+s^2t^2v+t^4w.
\]

It is smooth. Indeed, if all five partial derivatives vanished and $s=0$, then $F_u=F_v=0$ would give $u=v=0$. If $t\ne0$, the equations $F_t=F_w=0$ would then be incompatible; if $t=0$, they would force all coordinates to vanish. The case $t=0$ is symmetric. Thus a putative singular point has $st\ne0$. Scale $s=1$ and write $t=z$. The equations $F_s=F_t=F_v=0$ give

\[
u=-\frac{z^2v}{2},\qquad
w=-\frac{v}{2z^2},\qquad
v^4=-\frac{z^2}{5}.
\]

Substitution into $F_u=0$ gives $z^{10}=16$, whereas $F_w=0$ gives $z^{10}=1/16$, a contradiction.

The fixed locus is

\[
\operatorname{Fix}(\iota|_X)=L\sqcup Q,
\]

where $Q=\{s=t=0,\ u^5+v^5+w^5=0\}$ is a smooth plane quintic of genus six.

## Normal bundle

The normal sequence along $L$ is

\[
0\longrightarrow N_{L/X}
\longrightarrow\mathcal O_L(1)^{\oplus3}
\xrightarrow{(s^4,\,s^2t^2,\,t^4)}\mathcal O_L(5)
\longrightarrow0.
\]

The two syzygy columns

\[
\begin{pmatrix}-t^2\\s^2\\0\end{pmatrix},
\qquad
\begin{pmatrix}0\\-t^2\\s^2\end{pmatrix}
\]

define a map $\mathcal O_L(-1)^{\oplus2}\to\mathcal O_L(1)^{\oplus3}$ into the kernel. They have rank two everywhere, including at $s=0$ and $t=0$. They therefore identify

\[
N_{L/X}\simeq\mathcal O_L(-1)^{\oplus2}.
\]

The involution acts trivially on the tangent direction of each fixed curve and by $-1$ on its two normal directions.

## Quotient

Put $Y=X/\langle\iota\rangle$, with quotient map $q:X\to Y$. The linear involution on the five homogeneous coordinates has determinant $+1$, and the defining equation is invariant. The residue description of the quintic's holomorphic three-form shows that this form is invariant. Thus $K_Y\simeq\mathcal O_Y$.

Locally analytically at a point of either fixed curve, the quotient is

\[
(\mathbb C^2/\{\pm1\})\times\mathbb C.
\]

These are Gorenstein canonical singularities. The finite quotient is $\mathbb Q$-factorial: a local Weil divisor pulls back to a Cartier divisor on the smooth cover, and the norm makes a positive multiple Cartier downstairs. The quotient is projective.

Blowing up the reduced singular locus gives a projective morphism $\pi:\widetilde Y\to Y$. In the displayed local model it is the minimal resolution of $A_1$ times a smooth curve, so $\widetilde Y$ is smooth and $\pi$ is crepant. Along $C=q(L)\simeq\mathbb P^1$, the exceptional surface is $\mathbb P(N_{L/X})\simeq\mathbb P^1\times\mathbb P^1$. No global product description of a neighbourhood of $C$ is asserted.

The smooth resolution also satisfies $H^1(\widetilde Y,\mathcal O_{\widetilde Y})=H^2(\widetilde Y,\mathcal O_{\widetilde Y})=0$: these groups vanish on the smooth quintic, taking invariants gives the vanishings on $Y$, and canonical singularities are rational.

## Projective obstruction

Lefschetz gives $\rho(X)=1$. Finite pullback injects $N^1(Y)_{\mathbb R}$ into $N^1(X)_{\mathbb R}$, while projectivity supplies an ample class on $Y$. Hence

\[
\rho(Y)=1.
\]

Fix an ample Cartier divisor $A$ on $Y$. Every nonzero effective $\mathbb Q$-Cartier divisor $B$ is numerically $aA$ with $a>0$, since $BA^2>0$. Therefore

\[
B\cdot C=a(A\cdot C)>0.
\]

Likewise, any nonzero nef class on $Y$ is ample. A nontrivial birational contraction to a projective target would pull back an ample divisor to a nonzero nef class vanishing on a contracted curve. This is impossible. In particular, there is no small contraction to a projective target and no actual small Mori contraction. This argument does not exclude contractions to nonprojective algebraic or analytic targets.

The negative normal data are nevertheless concrete. In the associated normal-cone model $\operatorname{Tot}(\mathcal O(-1)^{\oplus2})/\{\pm1\}$, a branch given by one fibre coordinate has twice its divisor cut out by the square coordinate, a section of the pullback of $\mathcal O(-2)$. Its $\mathbb Q$-Cartier degree on the zero section is $-1$. The preceding global positivity proves that this local-model effective branch cannot supply a global effective divisor on $Y$ with that degree. The missing step is extension of an effective section, not merely a negative normal-bundle calculation.

## Scope

This example has no nonzero nef nonbig class: Picard number one makes every nonzero nef class ample. It therefore does not satisfy the additional divisor hypothesis in the active Chern-null residual case, and it is not a counterexample to that case. It isolates the gap in an argument that tries to obtain a global negative effective divisor, or a small contraction to a projective target, solely from a rational transverse $A_1$ curve and its normal data.
