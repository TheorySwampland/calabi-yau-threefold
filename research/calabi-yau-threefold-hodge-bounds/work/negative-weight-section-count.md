# Section count for the negative-weight obstruction

## Status

Pending review. This companion note proves numerical estimates for twisted cotangent sections and combines them with [Many negative directions force an extension](negative-direction-dimension-criterion.md), especially its equations (21)–(22). The weighted Kuranishi construction and algebraization are proved in that linked note, rather than independently here. Its obstruction range uses the accepted [jet-bundle cutoff](jet-bundle-obstruction-cutoff.md).

Let $X$ be a smooth strict Calabi–Yau threefold, let $H$ be very ample, and assume $\rho(X)=h^{1,1}(X)=1$. Set

$$
d=H^3,\qquad c=c_2(X)H,\qquad h=h^{2,1}(X),
\qquad r=h^0(X,H)=\frac{2d+c}{12}.
$$

For $k\ge1$ write

$$
a_k=h^0(X,\Omega_X^1(kH)),\quad
b_k=h^1(X,\Omega_X^1(kH)),\quad
v_k=h^1(X,T_X(-kH)),\qquad s=a_1.
$$

The accepted bound from [Negative tangent section bound](negative-tangent-section-bound.md) is $s\le2d$. The sharper estimates here retain the actual value of $s$. The section estimates do not require $H$ to be primitive. The large-degree conclusion below additionally assumes primitivity and $d>625$.

The principal section estimate is

$$
\boxed{
a_k\le ks+2(k-1)r+\frac{k(k^2-1)}2d-k-1
\qquad(k\ge2).
}
\tag{1}
$$

In particular,

$$
\begin{aligned}
a_2&\le2s+2r+3d-3,\\
a_3&\le3s+4r+12d-4,\\
a_4&\le4s+6r+30d-5,\\
a_1+a_2+a_3+a_4&\le10s+12r+45d-12.
\end{aligned}
\tag{2}
$$

## Canonical surface section

Choose a general smooth $S\in|H|$ and set $K=H|_S=K_S$. Kodaira vanishing and the divisor sequence give $q(S)=0$.

The restriction sequence

$$
0\longrightarrow\Omega_X^1
\longrightarrow\Omega_X^1(H)
\longrightarrow\Omega_X^1(H)|_S
\longrightarrow0
$$

has zero map $H^1(X,\Omega_X^1)\to H^1(X,\Omega_X^1(H))$. Indeed, its source is spanned by $c_1(H)$, while multiplication of that class by the section defining $S$ vanishes. This last assertion follows from the first-jet sequence: its connecting map on $H^0(X,H)$ is multiplication by $c_1(H)$, and every global section has a global first jet.

Since $H^0(X,\Omega_X^1)=0$, it follows that

$$
h^0(S,\Omega_X^1(H)|_S)=s+1.
$$

Twisted conormal restriction gives

$$
0\longrightarrow\mathcal O_S
\longrightarrow\Omega_X^1(H)|_S
\longrightarrow\Omega_S^1(K)
\longrightarrow0.
$$

Because $q(S)=0$, the resulting exact equality is

$$
\boxed{h^0(S,\Omega_S^1(K))=s.}
\tag{3}
$$

This is the step using Picard rank one; an estimate that treats $\Omega_S^1(K)$ as an unrelated surface bundle loses this information.

## Curve restriction

Choose a general smooth $C\in|K|$ on $S$, and put $M=H|_C$. Equivalently, $C$ is the intersection of two general members of $|H|$. Adjunction gives

$$
K_C=2M,\qquad \deg M=d,\qquad g(C)=d+1.
$$

The line-bundle restriction sequence and Riemann–Roch give

$$
h^0(C,M)=r-2,\qquad
h^0(C,2M)=d+1,\qquad
h^0(C,mM)=(m-1)d\quad(m\ge3).
\tag{4}
$$

Write $u_k=h^0(S,\Omega_S^1(kK))$. The conormal sequence of $C\subset S$ gives

$$
0\longrightarrow\mathcal O_C((k-1)M)
\longrightarrow\Omega_S^1(kK)|_C
\longrightarrow\mathcal O_C((k+2)M)
\longrightarrow0.
$$

Combining it with restriction from $S$ to $C$ yields

$$
u_k\le u_{k-1}+h^0(C,(k-1)M)+h^0(C,(k+2)M).
\tag{5}
$$

Starting from $u_1=s$, equations (4)–(5) give

$$
u_2\le s+r+3d-2,
\qquad
u_k\le s+r+(k^2-1)d-1\quad(k\ge3).
\tag{6}
$$

For clarity, the increment at $k=3$ is $(d+1)+4d=5d+1$, and every subsequent increment is $(2k-1)d$. This accounts for the constants in (6).

## Return to the threefold

Let $F_k=\Omega_X^1(kH)|_S$. Its conormal sequence is

$$
0\longrightarrow\mathcal O_S((k-1)K)
\longrightarrow F_k
\longrightarrow\Omega_S^1(kK)
\longrightarrow0.
$$

The plurigenus calculation gives

$$
h^0(S,K)=r-1,
\qquad
h^0(S,mK)=r+\frac{m(m-1)}2d\quad(m\ge2).
$$

Together with (6), this yields

$$
\begin{aligned}
h^0(S,F_2)&\le s+2r+3d-3,\\
h^0(S,F_k)&\le s+2r+\frac32k(k-1)d-1\quad(k\ge3).
\end{aligned}
\tag{7}
$$

Restriction from $X$ to $S$ gives $a_k\le a_{k-1}+h^0(S,F_k)$. Summing (7) from $2$ through $k$, with $a_1=s$, proves (1), and hence (2).

## Obstruction comparison

Positive Kodaira–Akizuki–Nakano vanishing gives $H^3(X,\Omega_X^1(kH))=0$ for $k>0$. Serre duality identifies its second cohomology with the dual of $H^1(X,T_X(-kH))$. Thus Riemann–Roch gives the exact identity

$$
b_k=a_k+v_k-\chi_k,
\qquad
\chi_k=\frac{k^3}{2}d-\frac{3k}{4}c+h-1.
\tag{8}
$$

Combining (1) and (8) gives, for $k\ge2$,

$$
b_k-v_k
\le k(s-2d)+(11k-2)r-k-h.
\tag{9}
$$

Suppose now that $H$ is primitive and $d\ge30$. The accepted index-specific extension argument gives $v_3=v_4=0$, as recorded immediately before equation (20) of [the dimension criterion](negative-direction-dimension-criterion.md). Put $b=b_2+b_3+b_4$. Summing (8) gives an exact cancellation of $v_2$ in

$$
\begin{aligned}
v_1+v_2-b
&=b_1+\sum_{k=1}^4\chi_k-\sum_{k=1}^4a_k\\
&\ge4h+b_1-10s-102r+20d+8.
\end{aligned}
\tag{10}
$$

Therefore the purely cohomological sufficient condition

$$
\boxed{4h+b_1>10s+102r-20d-8}
\tag{11}
$$

forces $v_1+v_2>b_2+b_3+b_4$. No bound on $v_2$ is needed for this weighted comparison.

For primitive $H$ and $d>625$, equation (21) of [the dimension criterion](negative-direction-dimension-criterion.md) establishes

$$
v_1+v_2\le b_2+b_3+b_4,
$$

because both the normal-$H$ and normal-$2H$ Fano extensions are excluded by their degree bounds. Therefore (10) gives the following necessary inequality throughout this range:

$$
\boxed{4h+b_1\le10s+102r-20d-8
=10s-3d+\frac{17}{2}c-8.}
\tag{12}
$$

In particular, on the additional locus $s=h^0(X,\Omega_X^1(H))=0$, this becomes

$$
h\le-\frac34d+\frac{17}{8}c-2-\frac14b_1
\le-\frac34d+\frac{17}{8}c-2.
\tag{13}
$$

Thus (13) is a combined bound for primitive very ample $H$ with $\rho(X)=1$, $d>625$, and $s=0$, relying on the integration theorem in the linked note. The remaining extra condition is $s=0$; this section count does not establish it. Replacing $s$ by its general bound $2d$ produces a substantially weaker estimate.

## Optional weight-two estimate

There is also a direct bound on $v_2$ when $v_3=0$. On the surface $S$, negative Kodaira–Akizuki–Nakano vanishing and $T_S\simeq\Omega_S^1(-K)$ give

$$
H^2(S,\Omega_S^1(kK))
\simeq H^0(S,\Omega_S^1(-kK))^*=0
\qquad(k\ge1).
$$

Since $c_2(S)=c+d$, surface Riemann–Roch gives

$$
\chi(S,\Omega_S^1(kK))=k^2d-\frac{4d+5c}{6}.
$$

Using (6), one obtains

$$
h^1(S,\Omega_S^1(kK))\le s-2d+11r-1
\qquad(k\ge3).
$$

The sequence $0\to\Omega_X^1(2H)\to\Omega_X^1(3H)\to F_3\to0$, together with $v_3=0$, gives $v_2\le h^1(S,F_3)$. Since $H^1(S,2K)=0$, the conormal sequence injects $H^1(S,F_3)$ into $H^1(S,\Omega_S^1(3K))$. Hence

$$
\boxed{v_2\le s-2d+11r-1.}
\tag{14}
$$

When also $v_4=0$, equations (9) and (14) imply

$$
b\le10s+104r-20d-10-3h
\le104r-10-3h.
\tag{15}
$$

Using the exact expression for $v_1$ in (8), a sufficient condition for the stronger comparison with weight one alone is

$$
4h+b_1>113r+11s-22d-9.
$$

The weighted comparison (11) retains the useful cancellation and is the preferred input to [the dimension criterion](negative-direction-dimension-criterion.md).

For the positive and negative Kodaira–Akizuki–Nakano conventions used above, see [Demailly, §1, Corollaries (1.4)–(1.5)](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/vanishing_anal.pdf).
