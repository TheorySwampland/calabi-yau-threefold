# The small adjoint cube and a complete-intersection centre

Date: 2026-10-28. Starting state: bc34ea1. Status: new geometric bounds and an exclusion at the attained adjoint minimum, with complete arguments below; pending separate mathematical review. The two nef conditions and the effective canonical divisor are retained. The general small-adjoint-cube branch remains open.

## Result

For a smooth strict projective Calabi–Yau threefold $X$, retain the [attained birational adjoint minimum](adjoint-minimum-production.md)

$$
\mu_{\rm adj}(X)=\min L^3,
\qquad
L\text{ and }A:=L-K_T\text{ integral, nef and big},
\tag{1}
$$

where $T$ ranges over smooth projective varieties birational to $X$. Write

$$
\nu=L^3,\qquad \omega=A^3,\qquad
K=K_T^\Omega\ge0,\qquad \delta=\nu-\omega.
\tag{2}
$$

The earlier minimum argument leaves the branch $1\le\omega\le728$. This note proves three statements relevant to that branch.

* If $T$ is the blowup of one smooth complete-intersection curve in positive multiples of a nef-big class $H_0$ on a smooth Calabi–Yau model, and the trace of $L$ is $tH_0$ with $t$ integral, then $\nu\le\omega^3$. Thus the small branch gives $\nu\le728^3$ in this presentation.
* More strongly, a simultaneous blowup of pairwise disjoint such curves, optionally together with disjoint points, cannot attain (1) if at least one curve is present. The proof compares with the actual admissible class $H_0$ on the original smooth model.
* Without attained minimality, small $\omega$ does not bound $\nu$: the existing cube-one point construction gives actual admissible pairs with $\omega=8$ and $\nu\to\infty$. Their systems $|nA|$ also have no uniform generically finite multiple.

For every admissible pair, there is additionally a precise section bound

$$
h^0(T,A)\le\omega+3.
\tag{3}
$$

Consequently, a large value of $\nu$ in the small branch would require a large contribution from sections on the canonical divisor scheme. No production or exclusion of that situation at an arbitrary minimum is proved here.

## The normal-bundle constraint

Let $X_0$ be a smooth strict projective Calabi–Yau threefold birational to $X$, and let $H_0$ be integral, nef and big. Put $h=H_0^3\in\mathbf Z_{>0}$. Suppose

$$
C=D_1\cap D_2,\qquad D_1\sim dH_0,\quad D_2\sim eH_0,
\qquad d,e\in\mathbf Z_{>0},
\tag{4}
$$

is a scheme-theoretic smooth connected complete-intersection curve. Blow it up:

$$
\pi:T=\operatorname{Bl}_C X_0\longrightarrow X_0,
\qquad E=\operatorname{Exc}(\pi).
$$

Assume

$$
L=t\pi^*H_0-bE,\qquad
A=t\pi^*H_0-sE,\qquad s=b+1,
\tag{5}
$$

are nef and big, with $t\in\mathbf Z_{>0}$. Nefness on an exceptional fibre forces $b\in\mathbf Z_{\ge0}$, so $s\ge1$.

The complete intersection gives

$$
N_{C/X_0}\simeq
\mathcal O_C(dH_0)\oplus\mathcal O_C(eH_0).
\tag{6}
$$

Use the quotient convention $E=\mathbf P_C(N_{C/X_0}^*)$, with $\mathcal O_E(1)=\mathcal O_T(-E)|_E$; this identification is [Stacks Project, Lemma 37.17.3](https://stacks.math.columbia.edu/tag/0FUT). The two split quotients of $N_{C/X_0}^*$ give sections $\sigma_d,\sigma_e$ of $E\to C$. On them,

$$
A|_{\sigma_d}\simeq\mathcal O_C((t-sd)H_0),
\qquad
A|_{\sigma_e}\simeq\mathcal O_C((t-se)H_0).
$$

Since $H_0C=deh>0$, nefness of $A$ gives the actual geometric constraint

$$
\boxed{t\ge s\max\{d,e\}.}
\tag{7}
$$

An intersection calculation using only $A^3>0$ would not retain this constraint.

## A bound for one curve

The blowup intersections are

$$
(\pi^*H_0)^2E=0,\qquad
\pi^*H_0E^2=-deh,\qquad
E^3=-de(d+e)h.
\tag{8}
$$

Set $a=sd$ and $c=se$. Equations (5), (7), and (8) give

$$
\omega=hF_t(a,c),\qquad
F_t(a,c)=t^3-3tac+ac(a+c),
\qquad 1\le a,c\le t.
\tag{9}
$$

For fixed $c\le t$, the polynomial is nonincreasing in $a$ on $[1,t]$, because

$$
\frac{\partial F_t}{\partial a}=c(2a+c-3t)\le0.
$$

The analogous assertion holds in $c$. Moreover,

$$
F_t(t,t)=0,\qquad F_t(t,c)=t(t-c)^2.
$$

Thus every integer pair in (9), other than $(t,t)$, satisfies $F_t(a,c)\ge t$: if $c<t$, increase $a$ to $t$; if $c=t$ and $a<t$, use symmetry. Bigness excludes $(a,c)=(t,t)$. Therefore

$$
\boxed{\omega\ge th.}
\tag{10}
$$

Both $t\pi^*H_0$ and $L$ are nef, and their difference is the effective divisor $bE$. Their cube difference is consequently nonnegative. Using the positive integer $h$,

$$
\boxed{
\nu\le t^3h\le(th)^3\le\omega^3.
}
\tag{11}
$$

This proves the first assertion without assuming that $(T,L)$ is a minimum. The stronger minimum exclusion below makes this single-curve case impossible at an actual minimum, irrespective of $\omega$.

## The disjoint-centre exclusion

Now blow up finitely many pairwise disjoint curves $C_i$ as in (4), with integers $d_i,e_i>0$, together with finitely many points disjoint from those curves and from each other. Denote the corresponding exceptional divisors by $E_i$ and $F_j$. Assume the integral trace has the form

$$
\begin{aligned}
L&=t\pi^*H_0-\sum_i b_iE_i-\sum_j m_jF_j,\\
K_T^\Omega&=\sum_iE_i+2\sum_jF_j,\\
A&=t\pi^*H_0-\sum_i s_iE_i-\sum_j(m_j+2)F_j,
\qquad s_i=b_i+1.
\end{aligned}
\tag{12}
$$

Nefness on the exceptional fibres or lines gives $b_i,m_j\ge0$. The normal-bundle argument on each $E_i$ is unchanged, so

$$
t\ge s_i\max\{d_i,e_i\}.
\tag{13}
$$

Disjointness eliminates mixed exceptional intersections. The canonical gap is exactly

$$
\delta=\sum_i\delta_i+
\sum_j\bigl((m_j+2)^3-m_j^3\bigr),
\tag{14}
$$

where

$$
\delta_i=d_ie_ih\left[
3(2s_i-1)t-(3s_i^2-3s_i+1)(d_i+e_i)
\right].
\tag{15}
$$

By (13), $d_i+e_i\le2t/s_i$. Substitution gives

$$
\boxed{
\delta_i\ge td_ie_ih\left(3-\frac2{s_i}\right)
\ge th\ge h.
}
\tag{16}
$$

Every point term in (14) is positive. If there is at least one curve, $\omega>0$ and (14)–(16) imply

$$
\nu=\omega+\delta>h.
\tag{17}
$$

But $(X_0,H_0)$ itself is admissible in (1), since $K_{X_0}=0$. Therefore

$$
\mu_{\rm adj}(X)=\mu_{\rm adj}(X_0)\le h<\nu.
\tag{18}
$$

This proves the exclusion. It is not merely a numerical obstruction to one attempted descent: an actual, already available smooth Calabi–Yau model has a strictly smaller admissible integral cube. The exclusion does not require $\omega\le728$.

## The section surplus on the canonical divisor

For completeness, (3) follows directly from the complete linear system. The case $h^0(A)=0$ is immediate. Resolve its base ideal and write

$$
q^*A=M+G,\qquad M\text{ generated},\quad G\ge0.
$$

Set $r=h^0(A)$, and let $Y\subset\mathbf P^{r-1}$ be the image of the complete system, of dimension $k$. Both $q^*A$ and $M$ are nef. For $k\ge1$, the positive integral degree of $q^*A$ on a general fibre gives

$$
\omega=(q^*A)^3\ge(q^*A)^{3-k}M^k
\ge\deg Y\ge r-k.
\tag{19}
$$

The first inequality follows successively from the effective difference $G$. For the second, the restriction of a nef-big divisor to a general fibre of a dominant morphism is big: a Kodaira decomposition restricts to an ample class plus an effective divisor on a fibre not contained in its support. Its top intersection is therefore a positive integer. For $k=3$, use the positive degree of the generically finite map instead. The last inequality is the degree bound for a nondegenerate integral projective variety. If $k=0$, then $r=1$. These cases prove $r\le\omega+3$.

Multiplication by the canonical section gives

$$
0\longrightarrow\mathcal O_T(A)
\longrightarrow\mathcal O_T(L)
\longrightarrow\mathcal O_K(L)
\longrightarrow0.
\tag{20}
$$

Here $K$ is its full effective divisor scheme, with multiplicities. Combine (3) with the [proved section lower bound](adjoint-covering-curve.md), $h^0(L)>\nu/36$, to obtain

$$
\boxed{
\dim\operatorname{im}\bigl[H^0(T,L)\to H^0(K,\mathcal O_K(L))\bigr]
>\frac\nu{36}-\omega-3.
}
\tag{21}
$$

When $\omega\le728$, the right side is at least $\nu/36-731$. This identifies where a hypothetical large minimum must place its extra sections. It does not bound the divisor scheme or its section space.

## Small cube without minimality

Fix a smooth strict projective Calabi–Yau threefold $X_0$ and a free ample $H_0$. Take growing free multiples $D=nH_0$, and put $v=D^3$. The [cube-one construction](iterated-degree-production.md#a-cube-one-packing-with-delayed-three-dimensional-image) produces a blowup of $v-1$ distinct points,

$$
\pi:T\longrightarrow X_0,\qquad
B=\pi^*D-\sum_{j=1}^{v-1}F_j,
$$

with $B$ nef and big and

$$
B^3=1,\qquad
h^0(T,kB)=\binom{k+2}{2}\quad(1\le k\le v+1).
\tag{22}
$$

Every system in that range has surface image. The cited construction uses a transverse complete-intersection set of points and a non-Weierstrass point on its smooth complete-intersection curve; it supplies an actual nef class and the stated complete section spaces.

Set

$$
A=2B,\qquad
L=A+K_T^\Omega=2\pi^*D,
\qquad K_T^\Omega=2\sum_jF_j.
\tag{23}
$$

Both $A$ and $L$ are integral, nef and big, and

$$
\boxed{\omega=8,\qquad \nu=8v\longrightarrow\infty.}
\tag{24}
$$

Moreover, $|qA|$ has surface image whenever $2q\le v+1$. Thus neither a bound for $\nu$ nor a uniform generically finite multiple of $A$ follows from small $\omega$ and admissibility alone.

These are explicitly not minima: $\mu_{\rm adj}(X_0)\le H_0^3$ is fixed, while $\nu=8n^3H_0^3$. They do not give an unbounded-minimum or an unbounded-Hodge family. Their role is to show that any theorem resolving the small-$\omega$ branch must use attained minimality or additional geometry.

## Remaining scope

The complete-intersection result uses a trace proportional to one integral nef-big source class, the actual split normal bundle, and either one centre or a simultaneous disjoint collection. Arbitrary curve centres, other trace classes, intersecting centres, and successive blowups introduce geometry not controlled by (7) or the additive formula (14). Point-only presentations also remain after the disjoint-centre exclusion.

The section surplus (21) supplies no admissible operation removing that surplus: a replacement still has to satisfy both nef-big conditions on its smooth model. The current results therefore eliminate a concrete class of putative minimizing models and explain why the small cube alone cannot close the remaining branch. No uniform bound for $\mu_{\rm adj}$ or unrestricted Hodge bound is asserted.
