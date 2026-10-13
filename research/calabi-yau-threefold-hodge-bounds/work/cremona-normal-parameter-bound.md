# Cremona normal parameter bound

Research date: 2026-10-14. Varying the integer normal parameter in the split cubic compactification cannot yield unbounded Calabi–Yau geometry. For $a\geq4$, the anticanonical cubic becomes linear in one fibre coordinate, and its general integral member is rational. The symmetric conclusion holds for $a\leq-3$. More generally, every irreducible component of any member in these ranges is uniruled, so no smooth projective birational model can be a strict Calabi–Yau threefold.

Thus a necessary parameter range for this entire compactification mechanism, including crepant resolution, is

\[
\boxed{-2\leq a\leq3.}
\tag{1}
\]

This is a bound for the specified projective-bundle family, not for arbitrary projective Calabi–Yau threefolds. The argument is direct and is pending independent review.

## Coefficient cutoff

On the degree-five del Pezzo surface $S=\operatorname{Bl}_{p_1,p_2,p_3,p_4}\mathbb P^2$, retain

\[
C=-K_S,qquad
A=H-aE_2,qquad
B=H'+(a-1)E_2,qquad A+B=C.
\]

The quotient-convention projective bundle

\[
W_a=\mathbb P_S(\mathcal O\oplus\mathcal O(A)\oplus\mathcal O(B))
\]

has $-K_{W_a}=3\xi$. Its anticanonical sections are the cubic forms coming from $\operatorname{Sym}^3(\mathcal O\oplus\mathcal O(A)\oplus\mathcal O(B))$.

For $a\geq2$, every positive multiple of $A$ has no section, since a degree-$k$ plane curve cannot have multiplicity $ka>k$ at $p_2$. For $a\geq4$, the remaining coefficient which could be quadratic in the $A$ coordinate also vanishes:

\[
2A+B=A+C=4H-E_1-(a+1)E_2-E_3-E_4,
\]

\[
\boxed{H^0(S,A+C)=0\quad(a\geq4).}
\tag{2}
\]

The same elementary degree–multiplicity inequality proves (2), because $a+1>4$.

Consequently every cubic has the form

\[
\begin{aligned}
P={}&\alpha x_0^3+b x_0^2x_B+d x_0x_B^2+e x_B^3\\
&+x_Ax_B(c x_0+t x_B),
\end{aligned}
\tag{3}
\]

where the coefficients lie respectively in

\[
\alpha\in\mathbb C,\quad
b\in H^0(B),\quad d\in H^0(2B),\quad e\in H^0(3B),
\]

\[
c\in H^0(C),\qquad t\in H^0(B+C).
\]

There is no $x_A^2x_B$ term. Formula (3) is an identity of actual global sections, rather than an assertion about a formal normal expansion.

## Rationality and the crepant limit

Let $K=\mathbb C(S)$. On the generic fibre and the chart $x_B\ne0$, put $x=x_0/x_B$ and $y=x_A/x_B$. Equation (3) becomes

\[
(cx+t)y+\alpha x^3+bx^2+dx+e=0.
\tag{4}
\]

When $cx+t\ne0$ and the cubic is integral, (4) solves for $y$ and gives

\[
K(X)=K(x).
\tag{5}
\]

Since $S$ is rational, this proves that the general integral anticanonical member is a rational threefold. In particular, resolving its singularities cannot produce a smooth projective Calabi–Yau threefold.

The conclusion also survives special coefficients. If the coefficient $cx+t$ is nonzero but shares a factor with the remaining polynomial, the geometric generic fibre splits into rational components. If $c=t=0$, the equation is a binary cubic independent of $y$; after a finite extension of $K$, its reduced components are lines. Components contained in the omitted chart boundary are likewise lines over $K$. Thus every component dominating $S$ is ruled by rational curves after a finite base change. Any vertical threefold component is a projective-plane bundle over a curve, and is also uniruled.

For completeness, this excludes smooth projective Calabi–Yau birational models without relying only on the word “uniruled.” After a finite base change and resolution, a dominating component is dominated generically finitely by a ruled threefold over a surface. Such a ruled threefold has no holomorphic three-form, whereas a smooth projective threefold with trivial canonical bundle has a nonzero holomorphic three-form. Pullback by a generically finite dominant map in characteristic zero is injective on holomorphic forms. Birational invariance of those forms gives a contradiction.

The same obstruction can be seen in the singularity discrepancy. Formula (3) has multiplicity at least two along the quotient-$A$ section $S_A$. Blowing up this codimension-two ambient section has discrepancy one. The induced coefficient in the hypersurface canonical formula is therefore at most

\[
1-2=-1.
\tag{6}
\]

For a general cubic the transverse quadratic term has two distinct factors, and the cubic is singular in codimension one along $S_A$. It is already nonnormal there. The rationality argument is stronger than merely saying that this particular blowup is not crepant: no alternate resolution can restore a nonzero holomorphic three-form.

## Symmetric cutoff

In the second plane presentation,

\[
B=H'-(1-a)E'_2,
\qquad
C=3H'-E'_1-E'_2-E'_3-E'_4.
\]

If $a\leq-3$, the new coefficient $1-a$ is at least four. Applying (2)–(5) with $A$ and $B$ interchanged gives the same rationality and uniruledness obstruction. This proves (1).

The finite remaining parameters have genuinely different behavior:

* At $a=0,1$, the two summands are globally generated, and a smooth anticanonical member exists. The exact $a=1$ interface has the projective semistable completion in [anticanonical-pentagon-completion.md](anticanonical-pentagon-completion.md).
* At $a=2$, a general cubic has a rational curve of transverse $A_2$ singularities and a projective crepant resolution, as proved in [cremona-cubic-crepant-repair.md](cremona-cubic-crepant-repair.md). The parameter $a=-1$ is symmetric.
* At $a=3$, the coefficient in (2) is still effective: its divisor is $L_{12}+L_{23}+L_{24}+F$ for a moving fibre $F\in|H-E_2|$. The additional quotient-$B$ singular curve is also crepantly resolvable. [cremona-terminal-parameter.md](cremona-terminal-parameter.md) constructs a smooth strict Calabi–Yau model with $\chi=-36$ and $h^{2,1}-h^{1,1}=18$. Thus the terminal parameter is attained. The symmetric last parameter is $a=-2$.

The cutoff itself uses only the plane degree of $A+C$ and therefore does not disappear by adding more point blowups to the same plane presentation. Such changes can affect existence within the remaining finite interval, but cannot restore a missing quartic coefficient of multiplicity greater than four.

## Research consequence

The unbounded integer in the local normal-bundle construction ceases to be an unbounded integer in this compact Calabi–Yau construction. Once $|a|$ leaves (1), the generic cubic fibre loses genus one and becomes rational, rather than developing an increasing supply of crepantly resolvable Calabi–Yau singularities.

This rules out normal-parameter growth as a source of unbounded Hodge numbers in the displayed split-cubic family. It does not bound all possible changes of base, all log Calabi–Yau component assemblies, or the Hodge numbers in the original unrestricted question.
