# Rank-one normal Segre endpoint

## Status

New exploration result, 2026-10-16; complete proof below, pending human or separately commissioned review. The determinant-surface method proves that the relevant Segre equality for an actual projective normal bundle occurs only for a quintic hypersurface. Applied to the ordinary determinantal class with smaller residual rank one, this excludes its extremal second-Chern-ratio-two branch. The remaining possible growing branches are stated explicitly; their degree is not bounded here.

## Endpoint theorem

Let $X\subset\mathbf P^N$ be a smooth simply connected strict Calabi–Yau threefold with a nondegenerate embedding. Put

$$
H=\mathcal O_X(1),\qquad
d=H^3,\qquad
m=\frac{c_2(X)H}{d},\qquad
n=\frac{e(X)}{2d}.
\tag{1}
$$

Assume $m,n\in\mathbf Z$ and $m>0$. Let

$$
b=N-3,\qquad G=N_{X/\mathbf P^N}(-H).
$$

Then

$$
\boxed{(m+6)^2\ge4(4+2m-2n).}
\tag{2}
$$

Equality holds if and only if $X$ is a smooth quintic hypersurface in $\mathbf P^4$, in which case $(m,n)=(10,-20)$.

The equality conclusion does not require Picard rank one, primitivity, linear normality, or an ambient determinantal presentation. The hypotheses $m,n\in\mathbf Z$ are used to reduce equality to three integral line-bundle possibilities.

## Normal Chern identity

The Euler sequence and normal sequence make $G$ globally generated. Adjunction gives

$$
\det G=\mathcal O_X(4H).
\tag{3}
$$

Expanding the normal Chern character and twisting by $-H$ gives

$$
\operatorname{ch}_2(G)=c_2(X)-2H^2,\qquad
\int_X\operatorname{ch}_3(G)
=\left(\frac23-m-n\right)d.
$$

Consequently,

$$
\begin{aligned}
\int_Xc_2(G)H&=(10-m)d,\\
\int_Xc_3(G)&=(20-6m-2n)d.
\end{aligned}
\tag{4}
$$

In particular, nonnegativity of $c_2(G)H$ gives

$$
1\le m\le10.
\tag{5}
$$

With the quotient-projective-bundle convention for Segre classes,

$$
s_1(G)=c_1(G),\quad
s_2(G)=c_1(G)^2-c_2(G),\quad
s_3(G)=c_1(G)^3-2c_1(G)c_2(G)+c_3(G),
$$

the relevant degrees are

$$
\int_Xs_1(G)H^2=4d,\qquad
\int_Xs_2(G)H=(m+6)d,\qquad
\int_Xs_3(G)=(4+2m-2n)d.
\tag{6}
$$

## Determinant surface

Choose $b$ general global sections of $G$. They give a smooth connected determinant divisor $D\in|4H|$ and a line bundle $L$ on $D$ fitting into

$$
0\longrightarrow\mathcal O_X^{\oplus b}
\longrightarrow G
\longrightarrow i_*L
\longrightarrow0,
\qquad i:D\hookrightarrow X.
\tag{7}
$$

For completeness, global generation makes universal evaluation onto the fiberwise matrix space a submersion. The rank-$b-1$ stratum has codimension one and is smooth; the locus of rank at most $b-2$ has codimension four, so a general parameter avoids it on the threefold. Thus the determinant divisor is smooth and its cokernel is a line bundle on that divisor. Its connectedness follows from $H^1(X,\mathcal O_X(-4H))=0$. This is the same actual determinant-surface construction used in [Nonsquare Segre equality obstruction](nonsquare-segre-equality-obstruction.md).

On $\mathbf P_X(G)$ write $z=c_1(\mathcal O_{\mathbf P(G)}(1))$ and $h=\pi^*H$. The $b$ tautological hyperplanes corresponding to the chosen sections cut a surface isomorphic to $D$, with tautological line bundle $L$ and cycle class $z^b$. The projective bundle formula and (6) give

$$
(H|_D)^2=4d,\qquad
c_1(L)H|_D=(m+6)d,\qquad
c_1(L)^2=(4+2m-2n)d.
\tag{8}
$$

The Hodge index theorem on $D$, applied with the ample class $H|_D$, proves (2). Its equality case says

$$
c_1(L)=\frac{m+6}{4}H|_D
\quad\text{in }H^2(D,\mathbf R).
\tag{9}
$$

The classical equality statement is recorded precisely in [Yuan–Zhang, Appendix A, Theorem A.1](https://web.math.princeton.edu/~shouwu/publications/hodge-I-version2.pdf). Only the ample class on this surface is used; no proportionality conclusion is drawn on the whole projective bundle.

## Integral equality

Equality in (2) is equivalent to

$$
m^2+4m+20+8n=0.
\tag{10}
$$

Since $n$ is integral and $1\le m\le10$, reduction modulo eight leaves exactly

$$
(m,n)=(2,-4),\quad(6,-10),\quad(10,-20).
\tag{11}
$$

In these three cases,

$$
\ell=\frac{m+6}{4}=2,\ 3,\ 4
$$

is an integer. The homotopy Lefschetz theorem gives $\pi_1(D)=\pi_1(X)=0$; see [Bott, “On a theorem of Lefschetz”](https://doi.org/10.1307/mmj/1028998225). Hence $H^2(D,\mathbf Z)$ has no torsion and $H^1(D,\mathcal O_D)=0$. Equation (9) then upgrades to the actual line-bundle identity

$$
L\simeq\mathcal O_D(\ell H).
\tag{12}
$$

Pull (7) back along $\mathcal O_X(\ell H)\to i_*\mathcal O_D(\ell H)$. The resulting extension of $\mathcal O_X(\ell H)$ by $\mathcal O_X^{\oplus b}$ splits, since $H^1(X,\mathcal O_X(-\ell H))=0$. We obtain

$$
0\longrightarrow\mathcal O_X((\ell-4)H)
\longrightarrow
\mathcal O_X^{\oplus b}\oplus\mathcal O_X(\ell H)
\longrightarrow G
\longrightarrow0.
\tag{13}
$$

## Conormal exclusion

The accepted [conormal lemma](nonsquare-segre-equality-obstruction.md) gives

$$
H^1(X,N_{X/\mathbf P^N}^*)=0
\tag{14}
$$

for every strict Calabi–Yau threefold embedding. Briefly, the restricted Euler sequence identifies $H^1(\Omega^1_{\mathbf P^N}|_X)$ with $\mathbf C$, whose map to $H^1(\Omega_X^1)$ sends the generator to the nonzero class $c_1(H)$. The conormal long exact sequence and $H^0(\Omega_X^1)=0$ prove (14).

Twist (13) by $H$ and dualize. Writing $N=N_{X/\mathbf P^N}$ gives

$$
0\longrightarrow N^*
\longrightarrow
\mathcal O_X(-H)^{\oplus b}\oplus\mathcal O_X(-(\ell+1)H)
\longrightarrow\mathcal O_X((3-\ell)H)
\longrightarrow0.
\tag{15}
$$

For $\ell=2$ or $3$, the middle term has vanishing $H^0$ and $H^1$, while the final term has a nonzero section. Thus

$$
H^1(X,N^*)\simeq H^0(X,\mathcal O_X((3-\ell)H))\ne0,
$$

contradicting (14). This excludes the first two rows of (11), including the residual $(m,n)=(2,-4)$.

For $\ell=4$, the first map in (13) has a nonzero constant component in $\mathcal O_X^{\oplus b}$. Otherwise it would map only into $\mathcal O_X(4H)$, whose section must vanish somewhere, contrary to the locally free cokernel. Cancelling that constant component gives

$$
G\simeq\mathcal O_X^{\oplus(b-1)}\oplus\mathcal O_X(4H).
\tag{16}
$$

Nondegeneracy implies $H^0(X,G^*)=H^0(X,N^*(H))=0$: the conormal injection into $\Omega^1_{\mathbf P^N}(H)|_X$ and the twisted Euler sequence identify the latter space with a subspace of the linear equations of $X$. Thus (16) forces $b=1$ and $N=4$. A smooth Calabi–Yau hypersurface in $\mathbf P^4$ has degree five by adjunction.

Conversely, the normal bundle of a smooth quintic is $\mathcal O_X(5H)$, so $G=\mathcal O_X(4H)$ and equality is immediate. This proves the endpoint theorem.

## Primitive determinantal application

Consider an entire smooth expected ordinary determinantal Calabi–Yau threefold with smaller residual rank $a=1$. Retain the assumptions

$$
\pi_1(X)=0,\qquad
\operatorname{Pic}(X)=\mathbf Z[H],
$$

with a nondegenerate linearly normal embedding and primitive hyperplane class $H$. The established ambient integral $K$-class restriction gives

$$
c_2(X)=mH^2,\qquad e(X)=2nd,
\qquad m,n\in\mathbf Z.
\tag{17}
$$

The positive Chern pairing for a simply connected Calabi–Yau gives $m>0$. Write $v=h^0(X,H)=N+1=b+4$. Kodaira vanishing and Riemann–Roch give

$$
d(m+2)=12v.
\tag{18}
$$

A general hyperplane surface $S\in|H|$ is smooth with $K_S=H|_S$ very ample and $p_g(S)=v-1$. Castelnuovo's second inequality for a surface with birational canonical map gives

$$
d=K_S^2\ge3p_g(S)-7=3v-10.
$$

The primary surface-theory reference used here is [Ashikaga–Konno, “Algebraic surfaces of general type with $c_1^2=3p_g-7$,” Introduction](https://www.jstage.jst.go.jp/article/tmj1949/42/4/42_4_517/_pdf/-char/ja). Substitution of (18) yields

$$
\boxed{(m-2)d\le40.}
\tag{19}
$$

Consequently $m\ge3$ gives $d\le40$. An unbounded-degree sequence in the stated class must eventually have $m=1$ or $m=2$.

## Remaining branch

For $d>40$, the endpoint theorem makes (2) strict, since this is not a quintic. The accepted strict Euler lower bound $e>-6c_2(X)H$, recorded in [Fixed Chern pairing](fixed-chern.md), also applies. It is the very-ample case of [Kanazawa, *Chern Bounds and Tangent Geometry of Polarized Calabi–Yau Threefolds*, Theorem 5.3](https://arxiv.org/html/2609.17513v2#S5).

Because $\rho(X)=1$, the identity $2nd=e=2(1-h^{2,1})$ forces $n\le0$ for $d>40$. Combining these facts leaves precisely the following necessary possibilities:

| $m$ | Degree relation | Remaining $n$ | Hodge pair |
| --- | --- | --- | --- |
| $1$ | $d=4v$ | $0,-1,-2$ | $(1,1-nd)$ |
| $2$ | $d=3v$ | $0,-1,-2,-3$ | $(1,1-nd)$ |

Here “remaining” means not excluded by the proved restrictions; it is not an existence assertion. The $n=0$ rows have fixed Hodge pair $(1,1)$ even if their degree were to grow. The possible Hodge-growing branches are therefore

$$
(m,n)=(1,-1),(1,-2),(2,-1),(2,-2),(2,-3).
\tag{20}
$$

The discarded $(m,n)=(2,-4)$ branch satisfies all the corresponding non-strict Segre inequalities, so its exclusion uses the actual determinant surface, line-bundle resolution, and projective conormal vanishing. The argument gives no degree bound in the five rows of (20).

## Surface data retained

There is a concrete geometric form of the remaining difficulty. For the determinant surface (7), set

$$
A=4H|_D-L.
$$

Restricting the matrix map to $D$ shows that its kernel line is $A^{-1}$, so $A$ is globally generated. The intersection data are

$$
A\,H|_D=(10-m)d,\qquad
A^2=(20-6m-2n)d.
\tag{21}
$$

Moreover,

$$
H^0(D,A-H)=H^1(D,A-H)=0
\tag{22}
$$

in the present Picard-rank-one setting. Indeed, twisting (7) by $H$ and using $H^1(N)=H^2(N)=0$ gives $H^1(D,L(H))=H^2(D,L(H))=0$; surface Serre duality, with $K_D=4H|_D$, gives (22). Here $H^2(N)=0$ is dual to (14). The other vanishing follows from $H^2(N^*)=0$: the map $\mathbf C=H^1(\Omega^1_{\mathbf P^N}|_X)\to H^1(\Omega_X^1)=\mathbf C$ is an isomorphism, and $H^2(\Omega^1_{\mathbf P^N}|_X)=0$ by the restricted Euler sequence.

Thus the unresolved cases require genuine line bundles on the determinant surface satisfying (8), (21), and (22). The equality argument no longer forces such a line bundle to extend from $X$. No general classification or further exclusion of these strict-inequality cases is claimed.
