# Cremona cubic crepant repair

Research date: 2026-10-13. The projective-bundle compactification used for the completed $a=1$ interface in [anticanonical-pentagon-completion.md](anticanonical-pentagon-completion.md) has no smooth anticanonical member when $a\notin\{0,1\}$. At $a=2$, however, a general member has a controlled rational curve of transverse $A_2$ singularities. Two explicit projective ambient blowups resolve those singularities crepantly and give a smooth strict Calabi–Yau threefold.

This does not yet give an $a=2$ log Calabi–Yau semistable completion. The resolved anticanonical member fails the boundary-transversality input of the ordered-resolution theorem at other strata. The local and global hypersurface statements below are new deductions, pending independent review.

The ambient Chern calculation in [cremona-crepant-cubic-invariant.md](cremona-crepant-cubic-invariant.md) gives $\chi(X)=-60$ and therefore $h^{2,1}(X)-h^{1,1}(X)=30$. Individual Hodge numbers remain undetermined; the calculation does not identify the initial singular cubic's topological Euler characteristic with its virtual anticanonical Chern number.

## Cubic compactification

For any integer $a$, put

\[
A=H-aE_2,\qquad B=H'+(a-1)E_2,
\qquad A+B=C=-K_S,
\]

\[
W_a=\mathbb P_S(\mathcal O\oplus\mathcal O(A)\oplus\mathcal O(B)).
\tag{1}
\]

Use the quotient convention and write $\xi=c_1\mathcal O_{W_a}(1)$. Then $-K_{W_a}=3\xi$, and anticanonical equations are cubic forms with coefficients in the corresponding summands of $\operatorname{Sym}^3(\mathcal O\oplus\mathcal O(A)\oplus\mathcal O(B))$. Let $S_A$ and $S_B$ be the two quotient sections associated to $A,B$.

If $a\geq2$, then

\[
H^0(S,kA)=0\qquad(k>0).
\tag{2}
\]

Indeed a plane curve of degree $k$ cannot have multiplicity $ka>k$ at $p_2$. Consequently every cubic contains $S_A$, and its only potentially nonzero first normal derivative along $S_A$ is the coefficient

\[
s\in H^0(S,2A+B)=H^0(S,A+C).
\tag{3}
\]

The other first normal derivative has coefficient in $H^0(2A)=0$, while the pure cubic coefficient in $H^0(3A)$ vanishes identically. Since $A+C$ is nontrivial, a section (3) cannot be nowhere zero. Every anticanonical member is therefore singular somewhere along $S_A$. For $a\leq-1$, the same argument in the second plane presentation applies to $B=H'-(1-a)E_2$ and the section $S_B$.

This proves the scoped obstruction

\[
\boxed{
a\notin\{0,1\}\Longrightarrow
W_a\text{ has no smooth anticanonical hypersurface.}
}
\tag{4}
\]

It does not exclude a crepant resolution of a singular anticanonical member.

## General singularity at $a=2$

Now take

\[
A=H-2E_2,\qquad B=H'+E_2.
\]

The two mixed coefficient classes

\[
D=A+C=4H-E_1-3E_2-E_3-E_4,
\qquad T=B+C
\tag{5}
\]

are globally generated. For $D$, use

\[
D=2(H-E_2)+(2H-E_1-E_2-E_3-E_4),
\]

the sum of two line-pencil classes and the conic-pencil class through the four points. In the second plane presentation,

\[
T=4H'-E'_1-E'_3-E'_4
=H'+(H'-E'_1)+(H'-E'_3)+(H'-E'_4),
\]

again a sum of globally generated classes. A general divisor $D_s=(s=0)$ in $|D|$ is smooth and irreducible by Bertini, because $D^2=4>0$. Adjunction gives

\[
D^2=4,\qquad C\cdot D=6,\qquad p_a(D_s)=0.
\tag{6}
\]

Thus $D_s$ is a smooth rational curve.

The anticanonical system on $W_2$ has base locus exactly

\[
S_A\ \cup\ S_B(E_2).
\tag{7}
\]

To check this, the coefficient of $x_0^3$ removes every point with $x_0\ne0$. On $x_0=0$, if both $x_A,x_B$ are nonzero, the globally generated mixed coefficient $D$ removes the point. The pure $A$ section is always a base surface by (2). Finally $|3B|=3E_2+|3H'|$, so the pure $B$ section contributes exactly the curve $S_B(E_2)$.

Choose the coefficient of $x_Ax_B^2$ in $|T|$ to be nonzero on $E_2$. This is possible because $T$ is globally generated and $T\cdot E_2=0$; its restriction is a nonzero constant. That coefficient is a nonzero normal derivative along $S_B(E_2)$, so the general cubic is smooth there. Bertini gives smoothness off the base locus. Along $S_A$, it is smooth precisely where $s\ne0$.

Choose the coefficient of $x_0^3$ to be a nonzero constant and normalize it to one. Near $D_s\subset S_A$, use normal coordinates $u=x_0/x_A$, $v=x_B/x_A$. The cubic has the form

\[
P=u^3+v\bigl(s+u c+v t+u^2b+uvd+v^2e\bigr).
\tag{8}
\]

Since $s$ vanishes transversely, the expression in parentheses is a local coordinate $z$. Therefore the analytic singularity is exactly

\[
\boxed{vz+u^3=0}
\tag{9}
\]

times the smooth coordinate along $D_s$. A general cubic has no other singularity.

## Two projective crepant blowups

First blow up the smooth ambient section $S_A\subset W_2$. This is a codimension-two centre contained with multiplicity one in the general cubic. The ambient discrepancy and hypersurface multiplicity are both one, so the strict transform remains anticanonical.

Locally, blow up $(u,v)$. On $v=uw$, the strict equation from (9) is

\[
wz+u^2=0.
\tag{10}
\]

On the other chart $u=vw$, the strict equation is $z+v^2w^3=0$, which is smooth. The remaining singularity in (10) is the transverse $A_1$ locus $u=w=z=0$.

The locus $u=w=0$ is a globally defined smooth ambient section $Z\simeq S_A$: it is the intersection of the first exceptional divisor with the strict transform of the coordinate divisor $x_B=0$. It is contained in the strict cubic. Blow up $Z$. Again the centre has ambient codimension two and hypersurface multiplicity one, so this blowup is crepant on the hypersurface. Its two local strict equations are

\[
w_2z+u=0\quad(w=uw_2),
\qquad
z+wu_2^2=0\quad(u=wu_2),
\tag{11}
\]

both smooth. The resulting hypersurface $X$ is therefore smooth and projective, with $K_X\simeq\mathcal O_X$. Both ambient blowups are of a rational smooth fourfold, so its higher structure-sheaf cohomology vanishes. The anticanonical exact sequence and Serre duality give

\[
H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0.
\tag{12}
\]

Thus $X$ is a strict Calabi–Yau threefold. The crepant morphism resolves the rational curve of $A_2$ singularities; it is an isomorphism away from that curve on the hypersurface. In particular all modifications take place away from the quotient-$\mathcal O$ section that carries the designated Cremona interface.

## Remaining degeneration issue

The two ambient centres are strata of the full split-bundle boundary, so its reduced toroidal transforms remain SNC anticanonical divisors. However, the smooth strict cubic is not transverse to every boundary stratum. Already before the blowups it contains the curve $S_B(E_2)$, a triple-boundary stratum, even though it is smooth there. The two modifications near $S_A$ do not alter this separate curve.

Consequently the stratified-Bertini hypothesis used in the explicit ordered semistable resolution for $a=1$ has not been established here. Smoothness of $X$ and the presence of an SNC anticanonical special divisor alone do not prove the desired log Calabi–Yau semistable completion. A further compatible treatment of these boundary strata is required.

The result proves both a limit of the original cubic compactification and an actual projective crepant escape from that limit. It produces a smooth strict Calabi–Yau model for $a=2$, but no unbounded parameter, fixed-charge growth family, or completed $a=2$ degeneration.
