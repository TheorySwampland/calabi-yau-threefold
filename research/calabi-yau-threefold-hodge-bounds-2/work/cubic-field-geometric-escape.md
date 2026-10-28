# A geometric escape from the cubic-field sector

Date: 2026-10-28. Status: new deduction continuing commit `d8741b3`, with complete arguments below; pending separate mathematical review. It closes the cyclic rank-four dynamic sector identified in [rank-four-dynamic-cubic.md](rank-four-dynamic-cubic.md). It does not prove the unrestricted Hodge bound.

## Result

Let $X$ be a smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. If

$$
\rho(X)\le4,\qquad \operatorname{Aut}(X)\text{ is infinite},
\tag{1}
$$

then its Hodge sum belongs to the uniformly bounded sector $B_0$ of [nef-reduction.md](nef-reduction.md#main-reduction).

The additional case is $\rho=4$. More precisely, the irreducible cubic-field spectral case produces an effective prime divisor $E$ on the fixed rational line and a rational nef big divisor $D$ with

$$
\boxed{c_2(X)E<0,\qquad c_2(X)D=0.}
\tag{2}
$$

The semiample contraction of $D$ contracts $E$ to a point. Thus this case enters the classified birational $c_2$-contraction sector. The production argument uses actual sections and surface Hodge index; it does not assert realizability of an abstract norm cubic.

## Input and provenance

The following earlier deductions are used as recorded, without an independent audit.

* An infinite-order numerical action of spectral radius one gives a rational nef nonbig class. Accepted semiampleness and the fibered boundedness theorem then apply. This argument, including the finite numerical kernel, is in [nef-reduction.md](nef-reduction.md#an-automorphism-of-spectral-radius-one), with its earlier provenance recorded in [nef-arithmetic-selection.md](nef-arithmetic-selection.md#provenance-and-input).
* A quadratic first dynamical degree gives an equivariant genus-one fibration in every Picard rank by [nef-arithmetic-selection.md](nef-arithmetic-selection.md).
* A nonzero rational nef Chern-null class lies in the fibered or classified birational $c_2$-contraction sector. The classification and nonsimply connected scope are recorded in [nef-reduction.md](nef-reduction.md#the-second-chern-face), citing [Oguiso–Sakurai, Theorems 3.3 and 3.4](https://arxiv.org/pdf/math/9909175).
* In rank four, after an even power of a positive-entropy automorphism, the remaining spectral alternative is a fixed rational line plus an irreducible totally real cubic block. Its actual intersection form is the norm form derived in [rank-four-dynamic-cubic.md](rank-four-dynamic-cubic.md#the-actual-cubic-becomes-a-norm).

The new step is not further rational approximation inside the two nef eigenrays. Instead, the cubic-field dynamics supplies a negative-Chern effective divisor by a section count. Surface Hodge index then identifies one of its prime components, and a direct nef correction gives (2). No assumption about effectivity of the fixed class or termination of an arbitrary divisor program is added.

## Actual spectral configuration

It is enough to treat a rank-four automorphism whose characteristic polynomial is

$$
\chi_T(s)=(s-1)p(s),\qquad T=g^*|_{N^1(X)},
\tag{3}
$$

where $p$ is an irreducible cubic with three distinct positive real roots. Write them as

$$
\lambda,\quad\mu^{-1},\quad\eta=\mu/\lambda,
\qquad\lambda,\mu>1.
\tag{4}
$$

The first two are respectively the forward and backward nef Perron eigenvalues. The eigenvalue $1$ has a rational generator $w$ oriented by $c_2(X)w>0$. The other rational summand is a totally real cubic field $K$:

$$
N^1(X)_{\mathbf Q}=\mathbf Qw\oplus K,
\qquad c_2(X)(tw+z)=\kappa t,
\quad\kappa>0.
\tag{5}
$$

Choose real eigenvectors $e_1,e_2,e_3$ for the three roots, with $e_1,e_2$ nef. The previous norm-form deduction gives constants $a,B>0$ such that

$$
(tw+x_1e_1+x_2e_2+x_3e_3)^3
=-a t^3+6B x_1x_2x_3.
\tag{6}
$$

The eigenvectors satisfy $e_i^2=0$. Every ample class has strictly positive coordinates $t,x_1,x_2,x_3$ with these orientations. In particular, for an integral very ample class $H$ write

$$
H=t_Hw+h_1e_1+h_2e_2+h_3e_3,
\qquad t_H,h_1,h_2,h_3>0.
\tag{7}
$$

The real coordinates in the $K$ summand are nonzero scalar multiples of its three embeddings. Consequently a nonzero rational vector in $K$ has no zero eigen-coordinate.

For completeness, the properties needed here do not assume that every nef Chern-null class is nonbig. The irreducibility of $p$ gives the three square-zero eigenlines and the norm form. The ample Hodge-index form is the orthogonal sum of $-a t_H$ on $\mathbf Rw$ and an off-diagonal matrix of signature $(1,2)$ on $K_{\mathbf R}$, forcing the sign in (6). The two nef Perron classes fix the positive orientations in (7). These are deductions about an assumed actual automorphism, not additional cone axioms.

## A negative-Chern prime lies on the fixed line

Let $E$ be any effective prime divisor, and write

$$
E=t_Ew+x_1e_1+x_2e_2+x_3e_3.
$$

For every integer $n$, nefness of $e_1,e_2$ and ampleness of $g^{n*}H$ give

$$
e_1E g^{n*}H
=B\bigl(x_2h_3\eta^n+x_3h_2\mu^{-n}\bigr)\ge0,
\tag{8}
$$

$$
e_2E g^{n*}H
=B\bigl(x_1h_3\eta^n+x_3h_1\lambda^n\bigr)\ge0.
\tag{9}
$$

The eigenvalues are strictly ordered

$$
\mu^{-1}<\eta<\lambda,
$$

because the first and last are the spectral extrema and the cubic roots are distinct. Letting $n\to+\infty$ and $n\to-\infty$ in (8)–(9), after division by the respective positive dominant factors, yields

$$
x_1,x_2,x_3\ge0.
\tag{10}
$$

If $E$ has a nonzero $K$ component, rationality of its numerical class and the field-embedding observation after (7) make all three inequalities strict.

The form $q_E(A,C)=EAC$ has at most one positive eigenvalue. Indeed, normalize the integral projective surface $E$ and resolve that normalization. Pullback of divisors from $X$ realizes $q_E$ as a restriction of the surface intersection pairing, which has positive index one. This argument also applies when $E$ is singular or nonnormal.

On the other hand, (6) gives an orthogonal decomposition of $q_E$ into the value $-a t_E$ on $\mathbf Rw$ and

$$
B\begin{pmatrix}
0&x_3&x_2\\
x_3&0&x_1\\
x_2&x_1&0
\end{pmatrix}
\tag{11}
$$

on $K_{\mathbf R}$. If all $x_i>0$, the matrix in (11) has positive determinant and trace zero, hence signature $(1,2)$. Therefore $t_E<0$ would give two positive eigenvalues for $q_E$, a contradiction.

We have proved the actual geometric implication

$$
\boxed{c_2(X)E<0\quad\Longrightarrow\quad
E\equiv-cw\text{ for some }c\in\mathbf Q_{>0}.}
\tag{12}
$$

The sign follows either from $c_2(X)E=\kappa t_E<0$ or from $H^2E>0$ and $H^2w<0$. No finiteness theorem for exceptional divisors is needed.

## The orbit sum forces a negative-Chern divisor

Irreducibility of $p$ implies $\eta\ne1$, so $\lambda\ne\mu$. Replace $g$ by its inverse if necessary so that

$$
\lambda>\mu>1,\qquad \eta=\mu/\lambda<1.
\tag{13}
$$

The fact that $\mu^{-1}$ is the smallest eigenvalue also gives $\lambda<\mu^2$. For each positive integer $n$, set

$$
D_n=g^{n*}H+g^{-n*}H.
\tag{14}
$$

These are integral ample divisors, and Chern invariance gives

$$
c_2(X)D_n=2c_2(X)H.
\tag{15}
$$

Their eigen-coordinates are

$$
\begin{aligned}
t_n&=2t_H,\\
x_{1,n}&=h_1(\lambda^n+\lambda^{-n}),\\
x_{2,n}&=h_2(\mu^n+\mu^{-n}),\\
x_{3,n}&=h_3\bigl((\lambda/\mu)^n+(\mu/\lambda)^n\bigr).
\end{aligned}
\tag{16}
$$

All three field coordinates grow, although the Chern degree stays fixed. In the actual cubic (6),

$$
D_n^3\sim6Bh_1h_2h_3\lambda^{2n}.
\tag{17}
$$

For any fixed ample divisor $A$, mixed intersections grow strictly more slowly:

$$
D_n^2A=O((\lambda\mu)^n),\qquad
D_nA^2=O(\lambda^n).
\tag{18}
$$

Indeed, the three variable terms in $D_n^2A$ are constant multiples of $x_{1,n}x_{2,n}$, $x_{1,n}x_{3,n}$ and $x_{2,n}x_{3,n}$. Their rates are respectively $\lambda\mu$, $\lambda^2/\mu$ and $\lambda$; the first is largest because $\lambda<\mu^2$. Since $\mu<\lambda$, every rate in (18) is smaller than $\lambda^2$.

Choose once and for all a smooth divisor $S\in|3H|$. Let $L_n=D_n|_S$. Adjunction gives $K_S=S|_S$, which is very ample. A nonzero section of $2K_S$ gives an injection

$$
H^0(S,L_n)\hookrightarrow H^0(S,L_n+2K_S).
$$

Kodaira vanishing applies to

$$
L_n+2K_S=K_S+(L_n+K_S),
$$

because $L_n+K_S$ is ample. Surface Riemann–Roch consequently gives the explicit uniform bound

$$
h^0(S,L_n)
\le\frac12D_n^2S+\frac32D_nS^2+S^3+\chi(\mathcal O_S)
=O((\lambda\mu)^n).
\tag{19}
$$

On $X$, Kodaira vanishing and Calabi–Yau Riemann–Roch give

$$
h^0(X,D_n)
=\frac16D_n^3+\frac1{12}c_2(X)D_n
\sim Bh_1h_2h_3\lambda^{2n}.
\tag{20}
$$

The restriction exact sequence implies

$$
h^0(X,D_n-S)
\ge h^0(X,D_n)-h^0(S,L_n)>0
\qquad(n\gg0).
\tag{21}
$$

However,

$$
c_2(X)(D_n-S)=-c_2(X)H<0.
\tag{22}
$$

Here $c_2(X)H>0$ because the nonzero Chern functional is nonnegative on the nef cone and $H$ is interior. Decompose an effective divisor in $|D_n-S|$ into its prime components. At least one component $E$ has negative Chern degree, so (12) gives $E\equiv-cw$.

Thus the existence of the required fixed-line prime is produced by the section count, rather than assumed from the negative cube of $w$ or from Riemann–Roch applied only to multiples of $w$.

## An explicit nef big correction

Let $E\equiv-cw$ be the prime just obtained. Equations (6)–(7) give

$$
E^3=ac^3>0,\qquad
E^2H=-ac^2t_H<0,\qquad
EH^2=ac t_H^2>0.
\tag{23}
$$

In particular,

$$
(E^2H)^2=E^3\,EH^2.
\tag{24}
$$

Apply the surface Hodge-index equality case on a resolution of the normalization of $E$, using the pullback of $H|_E$, which has positive square. Equation (24) and the negative mixed sign imply

$$
E|_E\equiv-\frac{c}{t_H}H|_E.
\tag{25}
$$

This numerical identity descends to degrees on all curves in $E$. Define

$$
\boxed{D=H+\frac{t_H}{c}E\equiv H-t_Hw.}
\tag{26}
$$

The coefficient is positive and rational. Equation (25) gives $D|_E\equiv0$. For every curve $C$ not contained in $E$, effectivity of the Cartier divisor $E$ gives

$$
DC=HC+\frac{t_H}{c}EC>0.
$$

Thus $D$ is nef. Its fixed-line coordinate is zero, so

$$
c_2(X)D=0,\qquad
D^3=6Bh_1h_2h_3>0.
\tag{27}
$$

It is therefore big. The usual basepoint-free theorem, or the accepted semiampleness input, makes a divisible integral multiple semiample. Its connected-fiber contraction is birational; every contracted curve lies in $E$, and every curve in $E$ is contracted. Consequently $E$ maps to a point. This is a birational $c_2$-contraction and belongs to the uniformly bounded class in the input reduction.

Distinct effective prime divisors cannot both lie on the negative fixed ray, since their intersection with $H$ would be a positive multiple of $w^2H<0$. Thus the prime selected above is unique on that numerical ray. This uniqueness is not needed for the Hodge bound.

## Completion of the rank-four alternative

For $\rho=4$ and infinite automorphism group, the numerical image is infinite and has an infinite-order element. If its spectral radius is one, the inherited unipotent argument produces a fibration. Otherwise take an even power and use the nef Perron vectors and the invariant nonzero Chern functional. The characteristic polynomial is $(s-1)p(s)$ as in (3).

If the Chern functional is identically zero, the already bounded identity-contraction class applies. If $p$ is reducible, positivity of its roots and the rational-root theorem supply a second root $1$ and a reciprocal quadratic factor. The quadratic selection theorem gives a genus-one fibration. If $p$ is irreducible, the argument above produces a big rational Chern-null nef class. All cases therefore satisfy the same bound $B_0$.

The previously isolated virtually cyclic cubic-field configuration is consequently not a remaining unbounded sector: its orbit sum supplies the effective divisor missing from the earlier argument. This updates the rank-four residual description in [rank-four-dynamic-cubic.md](rank-four-dynamic-cubic.md), without changing the validity of that note's conditional norm-form deductions.

The unrestricted problem still includes finite-automorphism threefolds in every Picard rank and higher-rank dynamic sectors. The present section count uses the specific three positive field coordinates and their unequal rates. It does not provide an absolute polarization bound, a general controlled-transition theorem, or a rational nef selection for every higher-degree spectral block.
