# Cremona terminal parameter

Research date: 2026-10-14. At $a=3$, the cubic projective-bundle compactification still has a projective crepant resolution that is a smooth strict Calabi–Yau threefold. Its singular locus consists of five disjoint rational curves of transverse $A_2$ singularities. Two ambient section blowups resolve four of them, and one ambient curve blowup resolves the fifth. The resulting threefold has

\[
\boxed{\chi(X)=-36,\qquad h^{2,1}(X)-h^{1,1}(X)=18.}
\tag{1}
\]

These are new deductions, pending independent review. The construction reaches one parameter beyond [cremona-cubic-crepant-repair.md](cremona-cubic-crepant-repair.md), but still gives a finite example. It does not supply a semistable degeneration with the designated boundary, identify the individual Hodge numbers, or resolve the unrestricted Hodge boundedness problem.

## Coefficient divisor

Let $S$ be the blowup of $\mathbb P^2$ at four points in general position. Retain the classes

\[
H'=2H-E_1-E_3-E_4,\qquad
C=-K_S=3H-E_1-E_2-E_3-E_4.
\]

At $a=3$, set

\[
A=H-3E_2,\qquad B=H'+2E_2,\qquad A+B=C,
\]

\[
W=\mathbb P_S(\mathcal O\oplus\mathcal O(A)\oplus\mathcal O(B)),
\qquad -K_W=3\xi.
\tag{2}
\]

Use the quotient convention. Since $H^0(S,kA)=0$ for all $k>0$, a general anticanonical cubic, with its nonzero constant coefficient normalized to one, has equation

\[
P=x_0^3+b_Bx_0^2x_B+d_{2B}x_0x_B^2+e_{3B}x_B^3
+c_Cx_0x_Ax_B+t_Tx_Ax_B^2+s_Dx_A^2x_B=0,
\tag{3}
\]

where subscripts specify the coefficient line bundle and

\[
D=A+C=4H-E_1-4E_2-E_3-E_4,
\qquad T=B+C.
\]

Write $L_{2i}=H-E_2-E_i$ for $i\in\{1,3,4\}$ and $F=H-E_2$. Because $D\cdot L_{2i}=-1$, each $L_{2i}$ is fixed in $|D|$. Subtracting the three fixed curves leaves the free pencil $|F|$. Consequently a general coefficient $s_D$ has zero divisor

\[
D_s=L_{12}+L_{23}+L_{24}+F_s,
\tag{4}
\]

where $F_s\in|F|$ is a general smooth member. These four rational curves are pairwise disjoint on $S$: they are strict transforms of four distinct lines through $p_2$. Each meets $E_2$ transversely once, at four distinct points.

The fixed part of $|kB|$ is $2kE_2$, with residual system $|kH'|$. Also

\[
T\cdot E_2=-1,\qquad
T-E_2=4H'-E'_1-E'_3-E'_4,
\tag{5}
\]

where $E'_1,E'_3,E'_4$ are the three exceptional classes in the second plane presentation. The last class equals $H'+(H'-E'_1)+(H'-E'_3)+(H'-E'_4)$, so is globally generated, and has degree zero on $E_2$. A general residual coefficient $t\in H^0(S,T-E_2)$ therefore restricts to a nonzero constant on $E_2$. Locally, with $z=0$ defining $E_2$, write

\[
b_B=z^2b,\qquad d_{2B}=z^4d,\qquad e_{3B}=z^6e,
\qquad t_T=zt,
\qquad t|_{E_2}\ne0.
\tag{6}
\]

## Singular locus

The base locus of the complete cubic system is the union of the quotient-$A$ section $S_A$, the curve $K=S_B(E_2)$ on the quotient-$B$ section, and three fibre lines

\[
\ell_i=\{x_0=0\}\subset W_{q_i},\qquad
q_i=E_2\cap L_{2i},\quad i\in\{1,3,4\}.
\tag{7}
\]

Indeed $x_0^3$ removes points with $x_0\ne0$; the residual system $|3H'|$ removes every point with $x_B\ne0$ over $S\setminus E_2$; over $E_2$, at points with $x_Ax_B\ne0$, the only surviving coefficient is $s_D$, whose base locus on $E_2$ consists of the three $q_i$. The remaining possibilities are the two quotient sections just listed. Bertini gives smoothness of a general cubic off this base locus.

For the chosen cubic, the analogous fibre line over $E_2\cap F_s$ is also contained in $P=0$. On any of these four fibre lines away from its two section endpoints, differentiation along $E_2$ gives $x_A^2x_B\,ds_D\ne0$. Thus these portions are smooth, including the three fixed base lines.

Near $S_A$, put $u=x_0/x_A$, $v=x_B/x_A$. Equation (3) takes the form

\[
u^3+v\bigl(s_D+uc_C+vt_T+u^2b_B+uvd_{2B}+v^2e_{3B}\bigr)=0.
\tag{8}
\]

Along any component of the smooth divisor $D_s$, the expression in parentheses is a local coordinate $w$. The analytic equation is therefore $u^3+vw=0$ times a smooth curve coordinate. This gives four disjoint rational curves of transverse $A_2$ singularities on $S_A$, and smoothness elsewhere on $S_A$.

Near $K$, use the chart $x_B=1$, with $u=x_0/x_B$, $v=x_A/x_B$. By (6),

\[
P=u^3+z^2bu^2+z^4du+z^6e+cuv+ztv+sv^2.
\tag{9}
\]

Here $K=(u=v=z=0)$ and $t$ is a unit along it. The quadratic part transverse to $K$ is $v(cu+tz+sv)$, of rank two at every point of $K$, including zeros of $c$ or $s$. Its one-dimensional kernel has $v=0$ and $z=-cu/t$. Restricting the cubic part to this kernel gives $u^3$ with coefficient one. The holomorphic splitting lemma with the curve coordinate as parameter identifies (9) with an $A_2$ equation transverse to $K$. The direct blowup calculation below also proves smooth crepant resolvability without relying on this normal-form identification.

Thus the complete singular locus of a general cubic consists of the four curves in $S_A$ and $K$. These five curves are pairwise disjoint.

## Crepant resolution

Blow up $S_A$ and then the section in its exceptional divisor given by the strict transform of $x_B=0$. These are exactly the two smooth codimension-two centres used in [cremona-cubic-crepant-repair.md](cremona-cubic-crepant-repair.md). At each stage the hypersurface has multiplicity one along the centre, so its strict transform remains anticanonical. The local equations $u^3+vw=0$, $u^2+v_1w=0$, and then the smooth equations from the second blowup apply separately to each of the four disjoint components of $D_s$.

The curve $K$ is disjoint from both section centres. Blow up $K$ in the ambient fourfold. Its codimension is three and the hypersurface multiplicity is two, so

\[
K_{\widetilde W}=f^*K_W+2E_K,\qquad
[\widetilde P]=f^*[P]-2E_K=-K_{\widetilde W}.
\tag{10}
\]

For completeness, smoothness of this last strict transform follows directly in all three charts of the blowup of $(u,v,z)$. The coefficients below are evaluated at the substituted base coordinate.

In the $u$ chart, set $v=uV$, $z=uZ$. Dividing by $u^2$ gives

\[
u+u^2Z^2b+u^3Z^4d+u^4Z^6e+cV+ZtV+sV^2=0.
\tag{11}
\]

On the exceptional divisor, $V(c+Zt+sV)=0$. At $V\ne0$, the $Z$ derivative is $tV\ne0$. At $V=0$, either the $V$ derivative is nonzero or the $u$ derivative is one.

In the $v$ chart, put $u=vU$, $z=vZ$. The equation is

\[
vU^3+v^2Z^2bU^2+v^3Z^4dU+v^4Z^6e+cU+Zt+s=0.
\tag{12}
\]

Its $Z$ derivative on the exceptional divisor is $t\ne0$.

In the $z$ chart, put $u=zU$, $v=zV$. The equation is

\[
zU^3+z^2bU^2+z^3dU+z^4e+cUV+tV+sV^2=0.
\tag{13}
\]

On the exceptional divisor, $V(cU+t+sV)=0$. At $V=0$, the only possible zero of the $V$ derivative satisfies $cU+t=0$, which forces $U\ne0$ and makes the $z$ derivative equal to $U^3\ne0$. At $V\ne0$, simultaneous vanishing of the $U$ and $V$ derivatives would force $c=s=0$, contradicting the exceptional equation because $t\ne0$. All three charts are smooth.

All blowups are projective and have smooth centres. The final ambient fourfold is smooth and rational, so its higher structure-sheaf cohomology vanishes. Adjunction and the anticanonical exact sequence, with Serre duality, give

\[
K_X\simeq\mathcal O_X,\qquad
H^0(X,\mathcal O_X)=\mathbb C,\qquad
H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0.
\tag{14}
\]

This proves that the resolved hypersurface is a smooth connected projective threefold in the specified strict Calabi–Yau class. The quotient-$\mathcal O$ section carrying the Cremona interface is disjoint from all three blowup centres.

## Euler characteristic

Write $\mathcal E(Y)=\int_Y(c_1c_3-c_1^2c_2)$ for the anticanonical Chern number of a smooth fourfold. This is the Euler characteristic of a smooth anticanonical member, but will first be used as an algebraic expression on the intermediate ambients. At $a=3$,

\[
A^2=-8,\qquad B^2=-3,\qquad AB=8,\qquad C^2=5.
\]

The general formulas derived in [cremona-crepant-cubic-invariant.md](cremona-crepant-cubic-invariant.md) give

\[
\begin{aligned}
\mathcal E(W)&=-24C^2+18AB=24,\\
\Delta_{S_A}\mathcal E&=8A^2+4AB=-32,\\
\Delta_Z\mathcal E&=4A^2+2AB=-16.
\end{aligned}
\tag{15}
\]

It remains to account for the curve blowup. The following expansion supplies that correction, independently of a heuristic count of exceptional fibres. Let $f\colon\widetilde Y\to Y$ blow up a smooth curve which is the transverse intersection of three smooth divisors of classes $P_1,P_2,P_3$ in a smooth fourfold. Write $L=c_1(Y)$, $e=[E]$, $n=P_1+P_2+P_3$, and $q=P_1^2+P_2^2+P_3^2$. The complete-intersection blowup formula of [Aluffi, *Chern classes of blow-ups*, Lemma 1.3](https://www.math.fsu.edu/~aluffi/archive/paper348.pdf) gives

\[
\frac{c(T\widetilde Y)}{f^*c(TY)}
=\frac{(1+e)\prod_{i=1}^3(1+P_i-e)}{\prod_{i=1}^3(1+P_i)}
=1-2e+en+(-eq-e^2n+2e^3)+\cdots.
\tag{16}
\]

Thus

\[
\begin{aligned}
c_1(\widetilde Y)&=L-2e,\\
c_2(\widetilde Y)&=c_2(Y)-2Le+en,\\
c_3(\widetilde Y)&=c_3(Y)-2c_2(Y)e+Len-eq-e^2n+2e^3.
\end{aligned}
\]

Since $f_*e=f_*e^2=0$, $f_*e^3=[K]$, and $f_*e^4=i_*c_1(N_{K/Y})$, only the terms $e^3(10L-2n)-4e^4$ contribute to the change in $\mathcal E$. Hence

\[
\boxed{\mathcal E(\widetilde Y)-\mathcal E(Y)
=\int_K\bigl(10L-6c_1(N_{K/Y})\bigr).}
\tag{17}
\]

Here $K$ is the transverse complete intersection of $x_0=0$, $x_A=0$, and $\pi^{-1}(E_2)$. Their normal degrees on $K$ are respectively

\[
B\cdot E_2=-2,\qquad (B-A)\cdot E_2=-5,\qquad E_2^2=-1.
\]

The two earlier blowups are disjoint from $K$, so these degrees are unchanged. Therefore

\[
\deg N_{K/Y}=-8,\qquad \deg L|_K=3B\cdot E_2=-6,
\qquad \Delta_K\mathcal E=10(-6)-6(-8)=-12.
\tag{18}
\]

The final anticanonical member is smooth, so (15) and (18) now give its actual Euler characteristic:

\[
\chi(X)=24-32-16-12=-36.
\]

The strict Calabi–Yau identity $\chi(X)=2(h^{1,1}(X)-h^{2,1}(X))$ proves (1). Determining the Picard rank and constructing a compatible semistable boundary remain separate problems.
