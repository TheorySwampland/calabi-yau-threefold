# The primitive midpoint and its canonical obstruction

Date: 2026-10-28. Assigned baseline: 609cf17. Status: new bounded alternative, an actual uniformly generated midpoint, and a divisorial requirement for repairing it; pending separate mathematical review. No general descent in the surviving primitive sector is proved.

## Result

Let $\pi:T\to X_0$ be the simultaneous blowup of distinct points on a smooth strict projective Calabi–Yau threefold. Consider the actual integral pair

$$
\begin{aligned}
L&=\pi^*H-\sum_{i=1}^N(r_i-2)E_i,\\
A&=L-K_T^\Omega=\pi^*H-\sum_{i=1}^Nr_iE_i,
\qquad r_i\ge2,
\end{aligned}
\tag{1}
$$

with both $L$ and $A$ nef-big. The trace $H$ is integral nef-big. Write

$$
F=\sum_iE_i,\quad K_T^\Omega=2F,\quad
\omega=A^3,\quad\nu=L^3,\quad
J=\sum_i r_i^2,\quad R=\sum_i r_i.
\tag{2}
$$

The target branch has $\nu=\mu_{\rm adj}(X_0)$ and $1\le\omega\le728$, with primitive source trace. The statements below hold for every pair (1), except where primitivity and Picard number one are explicitly assumed.

The integral midpoint

$$
\boxed{B=\frac{A+L}{2}=A+F=L-F}
\tag{3}
$$

is nef-big and, when $N>0$, has strictly smaller cube than $L$. It satisfies $2B-K_T=2A$, and $|1920B|$ is generated. Its birational Stein contraction preserves every canonical plane and is an isomorphism near their union. In particular, if $H$ is ample, $B$ is ample.

The missing second nef condition has the following exact alternative:

$$
\boxed{
J\le\omega\ \Longrightarrow\ \nu<7\omega;
\qquad
J>\omega\ \Longrightarrow\ B-K_T\text{ is not pseudoeffective}.
}
\tag{4}
$$

Thus the first branch already gives $\nu<5096$ when $\omega\le728$. In the other branch, small modifications and further extractions retaining the midpoint trace cannot make it admissible. Any successful smooth birational repair of this same class must discard at least one original canonical plane.

Finally, in the primitive Picard-one sector, integral nef indecomposability of $A$ is automatic, even without minimizing $\nu$. The previously proved indecomposability property therefore cannot by itself close that sector.

## What primitivity already forces

Assume

$$
\operatorname{NS}(X_0)/\mathrm{torsion}=\mathbf Z[H],
\tag{5}
$$

where $H$ is the primitive positive generator. Then $H$ is ample.

Suppose $A=P+Q$, where $P$ is integral nef-big and $Q$ is integral nef. Pushing through distinct point blowups preserves nefness: on a curve downstairs, use its strict transform and the nonnegative exceptional weights of a nef divisor. Hence the source traces of $P,Q$ are numerically $aH,(1-a)H$, respectively, for an integer $a$. Bigness of the first trace gives $a\ge1$, and nefness of the second gives $a\le1$. Thus $Q$ has zero trace.

A nef exceptional class on this point blowup is numerically zero. Indeed write it as $\sum_i c_iE_i$. Lines in $E_i$ force $c_i\le0$. The strict transform of a curve through the chosen point $p_i$ and avoiding all other centres forces $c_i\ge0$. Such curves are obtained as general complete intersections of sufficiently ample divisors through $p_i$. Therefore

$$
\boxed{A=P+Q\text{ as above implies }Q\equiv0.}
\tag{6}
$$

No use of $\mu_{\rm adj}$ was made. This shows precisely why attempting to force the forbidden nef summand from [the preceding descent theorem](canonical-section-production.md#an-actual-repair-for-a-nef-decomposition) cannot resolve the central Picard-one case.

There is a parallel restriction on source sections. If an effective divisor of class $H$ were $\sum_jm_jD_j$, write $D_j\equiv a_jH$. Each $a_j$ is a positive integer, because $H^2D_j>0$. The equality $\sum_jm_ja_j=1$ makes the divisor a single reduced prime. Thus every nonzero section in $|H|$ has an irreducible reduced source divisor. Its proper transform may acquire exceptional components in a subsystem, but it does not provide two effective source factors.

## The actual midpoint and its sections

Nefness and bigness of $B$ follow from (3). Its cube is

$$
\begin{aligned}
B^3&=\omega+\sum_i(3r_i^2-3r_i+1),\\
\nu-B^3&=\sum_i(3r_i^2-9r_i+7)>0\qquad(N>0).
\end{aligned}
\tag{7}
$$

Since

$$
2B-K_T=2A\text{ is nef-big},
\tag{8}
$$

[Fujino's effective base-point-free theorem, Theorem 1.1 and Remark 1.2](https://www.math.kyoto-u.ac.jp/~fujino/effective-final.pdf#page=1), applies with $a=2$ in dimension three and gives

$$
\boxed{|1920B|\text{ is generated}.}
\tag{9}
$$

This proves generation of the midpoint; it does not prove nefness or bigness of $B-K_T$.

There are also actual sections in degree one. Put $c=c_2(X_0)H$. The point-ideal pushforward and the fat-point exact sequence give $H^2(T,B)=H^3(T,B)=0$. Source vanishing and Riemann–Roch give

$$
\begin{aligned}
\chi(T,B)
&=\frac{H^3}{6}+\frac c{12}
-\sum_i\binom{r_i+1}{3}\\
&=\frac{\omega+R}{6}+\frac c{12}.
\end{aligned}
$$

Consequently

$$
\boxed{
h^0(T,B)-h^1(T,B)=\frac{\omega+R}{6}+\frac c{12}.
}
\tag{10}
$$

The original adjoint has a stronger section budget in this point presentation. Vanishing for $L$ and the same jet calculation give

$$
\boxed{
12h^0(T,L)=\nu+\omega+c+8R-8N>\nu.
}
\tag{10a}
$$

Here $c\ge0$ is the usual second-Chern nonnegativity for nef classes on a smooth Calabi–Yau threefold; see [Liu–Svaldi, §2.2](https://ems.press/content/serial-article-files/26684). Combining (10a) with the proved $h^0(T,A)\le\omega+3$, and putting $e=h^0(T,L)-h^0(T,A)$ for the actual extendable canonical surplus, yields

$$
\boxed{\nu<12e+11\omega+36.}
\tag{10b}
$$

Thus $e\le\omega$ already gives $\nu<23\omega+36\le16780$ in the small-cube branch. This bounds the objective when the actual surplus is small; it does not prove that the surplus is small at a minimum.

Restriction to the canonical planes still has a genuine lifting obstruction. The exact sequence

$$
0\longrightarrow\mathcal O_T(B)
\longrightarrow\mathcal O_T(L)
\longrightarrow\bigoplus_i\mathcal O_{E_i}(r_i-2)
\longrightarrow0
$$

and $H^1(T,L)=0$ identify the cokernel of its section restriction with $H^1(T,B)$. It is not assumed that every plane section extends.

## The midpoint contraction leaves canonical support intact

For a curve $C\not\subset F$, both terms in

$$
B\cdot C=A\cdot C+F\cdot C
\tag{11}
$$

are nonnegative. Thus $BC=0$ requires $AC=0$ and $FC=0$. It follows that $H\pi(C)=0$, and $C$ avoids every exceptional plane. Conversely an $H$-null source curve cannot meet a marked point: its strict transform would have negative $A$-degree. Its strict transform is therefore $B$-null.

On an exceptional plane,

$$
B|_{E_i}=\mathcal O_{\mathbf P^2}(r_i-1),
\tag{12}
$$

which is ample. Hence the complete list of $B$-null curves is

$$
\boxed{\text{strict transforms of the old }H\text{-null curves, all away from the centres}.}
\tag{13}
$$

The Stein contraction of (9) is birational because $B$ is big. Its positive-dimensional fibres contain $B$-null curves. None meets $F$ by (11)–(12), so the contraction is an isomorphism on a neighbourhood of $F$. The generated midpoint therefore retains every canonical plane. If $H$ is ample, there are no null curves at all; the birational Stein contraction is an isomorphism and $B$ is ample.

The same description holds for $L$ once the $r_i=2$ planes have been removed by the [maximal-adjoint-cube normalization](canonical-section-production.md#a-normalization-of-the-minimum). Thus in the primitive Picard-one sector, these interior classes furnish ample polarizations on the existing blowup rather than a contraction of its canonical support.

## The bounded branch and the pseudoeffective obstruction

The exact gap identity is

$$
\nu=\omega+6J-12R+8N.
\tag{14}
$$

If $J\le\omega$, this gives $\nu<7\omega$: for $N>0$, $r_i\ge2$ makes $12R-8N>0$; for $N=0$, $\nu=\omega<7\omega$. This proves the first branch of (4).

For the other branch, the intersection on each exceptional plane is $A^2E_i=r_i^2$. Therefore

$$
\boxed{
(B-K_T)A^2=(A-F)A^2=\omega-J.
}
\tag{15}
$$

Every pseudoeffective divisor has nonnegative intersection with the square of a nef divisor: this holds for effective divisors by restriction and then for their numerical limits. Thus $J>\omega$ makes $B-K_T$ non-pseudoeffective, proving the second branch of (4).

In particular, when a small-$\omega$ minimum exceeds this explicit bounded branch, generation of $B$ cannot be promoted to its second nef-big condition. That condition fails already at pseudoeffectivity.

## A repair must discard an original canonical plane

The obstruction (15) survives every small modification, because such a map identifies the pseudoeffective divisor cones and carries $B-K_T$ to the corresponding strict-transform class.

It also excludes repair by extraction alone. More generally, suppose $g:T'\dashrightarrow T$ is a birational contraction between smooth projective models such that every prime divisor of $T$ remains represented on $T'$. Suppose a proposed nef divisor $B'$ has trace $g_*B'\equiv B$. Choose canonical divisors from the same source volume form. Retention of all target primes gives

$$
g_*K_{T'}^\Omega=K_T^\Omega,
\qquad
g_*(B'-K_{T'})\equiv B-K_T.
\tag{16}
$$

Birational pushforward preserves pseudoeffectivity. If $J>\omega$, equation (16) rules out $B'-K_{T'}$ nef-big. This includes higher smooth models of $T$ and combinations of extraction with small modifications that retain every original prime.

Every nonexceptional prime of the point blowup comes from $X_0$ and must remain represented on any smooth birational model. To see this, its valuation has order zero on the nowhere-vanishing source volume form. If it were exceptional over another smooth model, pulling back that model's effective canonical divisor would give order at least one: the smooth exceptional discrepancy is positive and the canonical divisor is effective. This contradicts the order zero on $X_0$.

Therefore the only original primes that a smooth repair can discard are among $E_1,\ldots,E_N$. Together with (16), this proves the concrete requirement

$$
\boxed{
J>\omega\ \Longrightarrow\
\text{a smooth repair of the midpoint must discard at least one original }E_i.
}
\tag{17}
$$

Its own generated contraction does not do so by (13). Discarding planes and then choosing further extractions or a different integral divisor remains an additional construction; neither its existence nor preservation of the smaller cube is supplied here.

## Outcome

The primitive Picard-one sector already satisfies nef indecomposability without the minimum hypothesis, and its source sections do not split. The midpoint provides a genuine smaller integral nef-big class and uniform generation, but retains all canonical planes. Either the objective is already below $5096$ in the small-$\omega$ branch, or its second adjoint is non-pseudoeffective and a repair must remove an original divisorial valuation.

No uniformly bounded canonical surplus, universal support-removal construction, or unrestricted Hodge bound follows. The remaining operation must change the divisorial model and verify both nef-big conditions for its new integral class; small modifications and generation of the existing midpoint are insufficient.
