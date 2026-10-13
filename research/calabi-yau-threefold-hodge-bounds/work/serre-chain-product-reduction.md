# Product reduction of the natural Serre incidence chain

Research date: 2026-10-14. Status: new geometric reduction, pending independent mathematical review. The single higher-rank Serre incidence was excluded in [schoen-higher-rank-serre-obstruction.md](schoen-higher-rank-serre-obstruction.md). This note treats a genuinely different attempt with two projective-bundle factors and three equations. Its natural uncoupled end equations force the result to be an already known anticanonical del Pezzo product, rather than a three-/four-block host.

## Result

Let $A,B$ be smooth del Pezzo surfaces of degrees $a,b$. Let $E_A,E_B$ be globally generated rank-two bundles with

\[
\det E_A=-K_A,\quad c_2(E_A)=m_A,\qquad
\det E_B=-K_B,\quad c_2(E_B)=m_B.
\tag{1}
\]

Assume each bundle has a regular section whose zero scheme is reduced and whose blowup is del Pezzo. Write

\[
r_A=a-m_A\geq2,\qquad r_B=b-m_B\geq2.
\tag{2}
\]

These hypotheses hold for all the canonical Serre bundles of [schoen-two-block-host.md](schoen-two-block-host.md). Their construction uses the usual rank-two regular-section sequence, as in [Arrondo, *A home-made Hartshorne–Serre correspondence*](https://arxiv.org/abs/math/0610015); the blowup calculation needed here is proved directly below.

On

\[
\mathcal V=\mathbf P_A(E_A)\times\mathbf P_B(E_B)
\]

use quotient projectivization and tautological classes $u,v$. Choose general end sections $s_A\in H^0(E_A)$, $s_B\in H^0(E_B)$ and a general middle tensor $M\in H^0(E_A)\otimes H^0(E_B)$. Consider the three-incidence complete intersection

\[
Y=\{s_A=0,\ M=0,\ s_B=0\}\subset\mathcal V,
\qquad [s_A]=u, [M]=u+v, [s_B]=v.
\tag{3}
\]

Each equation means its contraction with the corresponding tautological quotient. Since $K_{\mathcal V}=-2u-2v$, the complete intersection has trivial canonical class whenever smooth.

In fact (3) has the exact geometric identification

\[
\boxed{Y\in|-K_{R_A}\boxtimes(-K_{R_B})|
\quad\text{on}\quad
R_A\times R_B,
\qquad R_A=\operatorname{Bl}_{Z(s_A)}A,quad
R_B=\operatorname{Bl}_{Z(s_B)}B.}
\tag{4}
\]

Here the displayed external product denotes the anticanonical line bundle of the product. The middle tensor ranges over its full space of sections. Thus a general (3) is a general smooth anticanonical hypersurface in the product of del Pezzo surfaces of degrees $r_A,r_B$, and

\[
\begin{aligned}
h^{1,1}(Y)&=20-r_A-r_B,\\
h^{2,1}(Y)&=20+r_A r_B-r_A-r_B.
\end{aligned}
\tag{5}
\]

These are actual product deformation families, already appearing as one-block Schoen successors. Equation (4) is not an identification inferred from (5).

For fixed $E_A,E_B$, every smooth expected-dimensional complete intersection in the full chain parameter space has this same product deformation-class label, even if its particular end sections are special. The geometric product presentation (4) is needed only at a general parameter point to establish that statement.

The projection to $A\times B$ is a projective small resolution of a nodal anticanonical hypersurface. Its node count and exceptional rank are

\[
N=m_A r_B+m_B r_A+m_A m_B,
\qquad \rho(Y/Z)=m_A+m_B.
\tag{6}
\]

For canonical Serre bundles, $m_A,m_B\geq2$. Consequently this displayed resolution cannot be the product contraction of a three-block or four-block first successor over the same $A\times B$, whose exceptional rank is respectively two or three. Its smooth deformation class also has different $h^{1,1}$ from such a first successor with the same active totals $a,b$.

## End equation is a blowup

Consider a regular section $s$ of a rank-two bundle $E$ on a smooth surface $A$, with reduced zero scheme $Z$. Locally at a zero, choose parameters $x,y$ in which $s=(x,y)$. If $[q_0:q_1]$ denotes the quotient coordinate of $\mathbf P(E)$, the tautological zero divisor is

\[
xq_0+yq_1=0.
\tag{7}
\]

After the fixed projective coordinate change $[q_0:q_1]=[-t_1:t_0]$, this is the usual incidence $xt_1-yt_0=0$ defining the blowup of $(x,y)$. Away from $Z$, the quotient annihilating $s$ is unique. These local descriptions glue canonically to

\[
Z(s\text{ in }\mathcal O_{\mathbf P(E)}(1))
\simeq\operatorname{Bl}_Z A.
\]

If $\pi:R\to A$ is the blowup and $F$ its total exceptional divisor, the tautological quotient restricts to

\[
\mathcal O_{\mathbf P(E)}(1)|_R
\simeq\pi^*(\det E)\otimes\mathcal O_R(-F).
\tag{8}
\]

This also follows from the regular-section sequence $0\to\mathcal O_A\to E\to I_Z\det E\to0$. With $\det E=-K_A$, (8) is exactly $-K_R$.

Regularity, reduced zero scheme, and ampleness of $-K_R$ are open in the section family. They hold at the distinguished Serre section by hypothesis, so they hold for a general section. Applying (8) on both sides of (3), the two end equations cut out $R_A\times R_B$, and the middle equation has its anticanonical class. This proves the scheme-theoretic identification in (4).

## Full middle family and Picard group

The restriction map from $H^0(E_A)$ to the anticanonical sections of $R_A$ is surjective. Indeed, on $\mathbf P_A(E_A)$ the divisor sequence is

\[
0\longrightarrow\mathcal O\xrightarrow{s_A}\mathcal O(u)
\longrightarrow\mathcal O_{R_A}(-K_{R_A})\longrightarrow0,
\tag{9}
\]

and $H^1(\mathcal O_{\mathbf P_A(E_A)})=H^1(\mathcal O_A)=0$. Its kernel on global sections is the line generated by $s_A$. The same holds on $B$. Tensoring these two surjections proves that the middle tensors in (3) induce every section of the anticanonical line bundle in (4).

A general middle divisor is therefore smooth by Bertini. Its anticanonical line bundle is ample, so Lefschetz on the fourfold $R_A\times R_B$ gives

\[
\operatorname{Pic}(Y)=\operatorname{Pic}(R_A)\oplus\operatorname{Pic}(R_B).
\tag{10}
\]

The factors have Picard ranks $10-r_A$ and $10-r_B$, proving the first formula in (5). Adjunction and the hypersurface sequence give the strict Calabi–Yau vanishings. The standard product Chern calculation gives $e(Y)=-2r_A r_B$, yielding the second formula in (5).

In particular, counting two auxiliary projective-line factors does not compute the added Picard rank. Each end equation replaces a surface by a blowup at all $m_A$ or $m_B$ zero points, with separate exceptional divisor classes. Those classes survive the ample middle hypersurface.

For the assertion about special end sections, take the full affine parameter space

\[
H^0(E_A)\times H^0(E_B)\times\bigl(H^0(E_A)\otimes H^0(E_B)\bigr).
\]

Its locus where (3) is smooth of the expected dimension three is a nonempty Zariski-open subset, hence irreducible and connected. The universal complete intersection there is smooth and projective. It contains the general product members established above and every smooth expected-dimensional special chain with the same bundles. Thus all such members have that same smooth projective deformation class. This argument does not require the special end divisors themselves to be smooth.

## Nodal product contraction

In local frames write the two end sections as vectors $a,c$ and the middle tensor as a $2\times2$ matrix $M$. Eliminating the two quotient coordinates gives the scalar equation

\[
a^{\perp T}Mc^\perp=0
\tag{11}
\]

on $A\times B$. The wedge identifications show that it is a section of $(-K_A)\boxtimes(-K_B)$. Away from $a=0$ and $c=0$, the incidence has a unique point over (11).

There are three kinds of exceptional fiber for a general middle tensor.

* Over each $p\in Z(s_A)$, there are $r_B=b-m_B$ points of $B\setminus Z(s_B)$ where the remaining linear equation vanishes identically. Each fiber is the exceptional line over $p$, giving $m_A r_B$ nodes in total.
* Over each $q\in Z(s_B)$, the symmetric construction gives $r_A=a-m_A$ exceptional lines, hence $m_B r_A$ nodes.
* At each of the $m_A m_B$ pairs $(p,q)\in Z(s_A)\times Z(s_B)$, the fiber is the smooth $(1,1)$ curve cut out by the middle equation in the two exceptional projective lines.

For the first count, on $\{p\}\times B$ the two entries of $Mc^\perp$ are anticanonical sections. Their common zero scheme has length $b$. At each of the $m_B$ zeros of $c$, the matrix $M$ is invertible for general choice, so that point occurs with multiplicity one. The remaining $b-m_B$ zeros are reduced. The symmetric argument gives the second count.

All assertions of generality can also be checked universally: the three coefficient bundles are globally generated, and the end zeros are regular. At a point with $a=0$, $c\ne0$, and $Mc^\perp=0$, the local equation is a nondegenerate pairing of the two normal coordinates of $a$ with the two remaining coefficient coordinates. At $a=c=0$, invertibility of $M$ gives the same nondegenerate four-variable quadratic form. Higher degeneracies impose an additional condition and are avoided. Thus (11) has precisely the ordinary double points just enumerated, and the incidence gives their standard small resolutions. There are no additional singularities or positive-dimensional fibers.

Let $e_p$ be the numerical curve class from the exceptional line over $p\in Z(s_A)$ and let $f_q$ be its counterpart from $q\in Z(s_B)$. The third kind of curve has class $e_p+f_q$. The first two kinds occur because $r_A,r_B\geq2$, and all the classes $e_p,f_q$ are independent by (10). Hence the exceptional rank is exactly $m_A+m_B$, proving (6).

Varying (11) in the full anticanonical linear system of $A\times B$ smooths its target to the degree-$(a,b)$ product family. The transition identity independently checks the count:

\[
h^{2,1}(Y_{a,b})-h^{2,1}(Y)
=N-(m_A+m_B).
\]

## Consequence for a higher-block host

For a $k$-block Schoen first successor with active totals $a,b$, the established product bridge has relative Picard rank $k-1$ and source Picard number

\[
19-a-b+k.
\]

The natural chain (3), with canonical Serre data, instead has source Picard number

\[
20-a-b+m_A+m_B.
\]

Their difference is $m_A+m_B+1-k$, which is positive for $k=3,4$ and $m_A,m_B\geq2$. Thus no special choice of end sections or middle tensor with smooth expected-dimensional zero locus supplies the intended source class over these active totals. Connectedness of the full smooth incidence locus proves this extension beyond the general product presentation.

For example, taking $A=B=\mathbf P^2$ and $E_A=E_B=T_{\mathbf P^2}$ gives $m_A=m_B=3$, $r_A=r_B=6$. The three-incidence chain is an anticanonical hypersurface in $\mathrm dP_6\times\mathrm dP_6$, of Hodge pair $(8,44)$, with a 45-node contraction of rank six. It is not the $(4,31)$ equal-three-block smoothing. This discrepancy comes from the actual blowup geometry, not merely from a missed parameter count.

The result concerns the uncoupled end equations $s_A(a)$ and $s_B(b)$ in (3). An end equation involving both base surfaces can escape the reduction; the flag chain of [schoen-three-block-flag-host.md](schoen-three-block-flag-host.md) has that feature. Its separate lattice obstruction must still be respected. A viable higher-block construction therefore needs more than adding two natural Serre incidence factors: it must couple the end data, or use another flag/quiver geometry that retains exactly the intended divisor lattice. No new general three-/four-block host or full enlarged Schoen closure is asserted here.
