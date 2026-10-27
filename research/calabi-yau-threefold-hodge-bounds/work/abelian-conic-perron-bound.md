# Abelian conic Perron bound

Date: 2026-10-27. Status: completed uniform degree bound for the nonparallel conic branch with two nonzero off-diagonal isogenies, pending separate mathematical review. The bound controls the entire effective boundary defect and both pulled-back terminal discriminants. It uses the actual endpoint cancellation for arbitrary internal links. The constant is deliberately coarse. The parabolic case in which one off-diagonal map vanishes and the case of a common ramification ray require separate arguments.

## Geometric setting

Use the [actual product cover](rational-abelian-chain-product-cover.md) of a rational-endpoint abelian path, so the common interface is

$$
A=C_-\times C_+,
\qquad C_-^2=C_+^2=0,
\qquad C_-\cdot C_+=1.
\tag{1}
$$

Suppose both polarized endpoint minimal model programs end in conic Mori caps. Let $h_i:A\to S_i$ be the terminal degree-two boundary map, let $j_i$ be its deck involution, and write $R_i$ for its ramification divisor. The [conic Mori reduction](rational-abelian-cap-mori-reduction.md#conic-output) gives

$$
Q_i=\frac14R_i,
\qquad Q_i^2=0,
\qquad Q_i\cdot C_i=1,
\qquad j_i^*Q_i=Q_i,
\tag{2}
$$

and the exact normal identity

$$
N_i+j_i^*N_i=16Q_i-U_i,
\qquad U_i=h_i^*\Delta_i\ge0,
\tag{3}
$$

where $N_i$ is the terminal boundary normal and $\Delta_i$ is the conic discriminant. Every effective divisor on $A$ is nef.

The [endpoint cancellation with internal links](abelian-link-polarization-transport.md#endpoint-cancellation) supplies nef real classes $P_i,B_i$ with

$$
N_-=P_-+B_+-B_-,
\qquad N_+=P_++B_--B_+,
\qquad j_i^*B_i=B_i.
\tag{4}
$$

Here $B_i$ is the terminal nef base restriction divided by the positive scalar $t_-+t_++L$. The sum

$$
S=P_-+P_+=N_-+N_+
\tag{5}
$$

is the integral effective sum of all endpoint blowup centres and all internal link defects, with their actual multiplicities. No common transported polarization is assumed.

The coefficients

$$
u_i=B_i\cdot Q_i
\tag{6}
$$

are strictly positive. Indeed, (3) gives $N_i\cdot Q_i\le0$, whereas the actual ample terminal boundary restriction is a positive multiple of $N_i$ plus a positive multiple of $B_i$. Its intersection with the nonzero nef class $Q_i$ is positive.

Assume that the two off-diagonal homomorphisms in the linear parts of the involutions are nonzero and that $Q_-$ and $Q_+$ are not proportional. Then, for the integral product polarization

$$
H_*=C_-+C_+,
\tag{7}
$$

one has

$$
\boxed{H_*\cdot(S+U_-+U_+)\le88\,646\,400.}
\tag{8}
$$

In particular this controls elliptic centres as well as positive-genus contributions; a square bound alone would not do so.

## Convex restriction on the involution

The invariant real divisor space of $j_i$ is spanned by $Q_i,C_i$. Since $B_i$ is invariant and nef, it has the form

$$
B_i=v_iQ_i+u_iC_i,
\qquad v_i\ge0,\quad u_i>0.
\tag{9}
$$

Put

$$
x=Q_-\cdot C_+,
\qquad y=Q_+\cdot C_-,
\qquad J=Q_-\cdot Q_+>0,
\qquad n_i=-N_i\cdot Q_i\ge0.
\tag{10}
$$

Intersecting the nef classes in (4) with the corresponding $Q_i$ gives

$$
u_-\ge x u_++Jv_++n_-,
\qquad
u_+\ge y u_-+Jv_-+n_+.
\tag{11}
$$

Consequently $xy\le1$.

Choose flat coordinates of unit area on the two elliptic factors. Translations do not affect divisor classes. Because $j_i$ preserves its endpoint Albanese map and acts by inversion on its elliptic fibre, its linear part has the form

$$
J_-=
\begin{pmatrix}-1&f\\0&1\end{pmatrix},
\qquad
J_+=
\begin{pmatrix}1&0\\g&-1\end{pmatrix},
\tag{12}
$$

where $f:C_+\to C_-$ and $g:C_-\to C_+$ are homomorphisms. Their derivative scalars satisfy $|f|^2=\deg f$ and $|g|^2=\deg g$ when nonzero. The ramification classes are the rank-one Hermitian forms

$$
Q_-\longleftrightarrow
\begin{pmatrix}1&-f/2\\-\bar f/2&|f|^2/4\end{pmatrix},
\qquad
Q_+\longleftrightarrow
\begin{pmatrix}|g|^2/4&-\bar g/2\\-g/2&1\end{pmatrix}.
\tag{13}
$$

Thus

$$
x=\frac{\deg f}{4},
\qquad y=\frac{\deg g}{4},
\qquad
\deg f\deg g\le16.
\tag{14}
$$

Both degrees are positive integers in the branch considered here. Hence each is at most $16$, and their sum is at most $17$.

## Uniform positive eigenform

The following estimate is uniform even for unequal positive weights. Let

$$
\mathcal A_{a,b}=a j_-^*+b j_+^*,
\qquad a,b>0,\quad a+b=1,
\tag{15}
$$

act on real Hermitian forms. There is a positive definite Hermitian form $M$ and a real number $\lambda\ge1$ such that

$$
\mathcal A_{a,b}(M)=\lambda M,
\qquad
\frac1{46656}I\le M\le19I.
\tag{16}
$$

Here $I$ represents $H_*$ and the inequalities are in the positive-semidefinite order. The eigenform need not be chosen rational: the fixed integral comparison class $H_*$ is what will count actual curves.

To prove this, put $G=J_-J_+$ and $\alpha=fg\in\operatorname{End}(C_-)$. Then

$$
\det G=1,
\qquad \operatorname{tr}G=\alpha-2,
\qquad
(\lambda_1-\lambda_2)^2=\alpha(\alpha-4)
\tag{17}
$$

for its two eigenvalues. Formula (13) gives $J=|1-\alpha/4|^2$, so the nonparallel hypothesis excludes $\alpha=4$. The nonzero-isogeny hypothesis excludes $\alpha=0$. Both $\alpha$ and $\alpha-4$ are nonzero endomorphisms of an elliptic curve; their squared absolute values are positive integral degrees. Therefore

$$
|\lambda_1-\lambda_2|\ge1.
\tag{18}
$$

By (14), the Frobenius norm bounds the operator norm of each $J_i$ by $\sqrt{18}$, so $\|G\|\le18$. Each eigenvalue has absolute value at most $18$. The spectral projector

$$
\Pi_i=\frac{G-\lambda_jI}{\lambda_i-\lambda_j}
\qquad(i\ne j)
\tag{19}
$$

therefore has operator norm at most $36$.

Let $\ell_1,\ell_2$ be unit left eigencovectors of $G$, and let $F_i=\ell_i^*\ell_i$ be their rank-one Hermitian forms. If $\theta$ is the angle between the eigencovector lines, the norm of the corresponding oblique rank-one projector is $1/\sin\theta$. Formula (19), applied equally to the transpose operator, gives

$$
\sin\theta\ge\frac1{36},
\qquad
F_1+F_2\ge\frac1{2592}I.
\tag{20}
$$

The second inequality follows because the eigenvalues of $F_1+F_2$ are $1\pm|\langle\ell_1,\ell_2\rangle|$ and $1-\cos\theta\ge\sin^2\theta/2$.

Each $J_i$ conjugates $G$ to $G^{-1}$ and consequently swaps its two eigencovector lines. Thus, for constants $c_i>0$,

$$
j_i^*F_1=c_iF_2,
\qquad j_i^*F_2=c_i^{-1}F_1,
\qquad \frac1{18}\le c_i\le18.
\tag{21}
$$

The bounds follow from $\|J_i\|\le\sqrt{18}$ and $J_i^{-1}=J_i$. Set $A_0=ac_-+bc_+$ and $B_0=ac_-^{-1}+bc_+^{-1}$. Then

$$
M=\sqrt{\frac{B_0}{A_0}}F_1+F_2,
\qquad \lambda=\sqrt{A_0B_0}\ge1.
\tag{22}
$$

The last inequality is weighted Cauchy–Schwarz. The first coefficient of $M$ lies in $[1/18,18]$. Combining this with (20) and $F_i\le I$ proves (16), since $18\cdot2592=46656$. No lower bound on $a$ or $b$ was used.

## Defect and discriminant estimate

Sum the two identities (3), substitute (4), and use $j_i^*B_i=B_i$. This gives the exact identity

$$
\sum_{i\in\{-,+\}}(P_i+j_i^*P_i)
+U_-+U_+
+(j_-^*+j_+^*-2\operatorname{Id})(B_-+B_+)
=16(Q_-+Q_+).
\tag{23}
$$

Use (16) with $a=b=1/2$. Pullback by an involution is self-adjoint for the intersection form, because it preserves intersections and is its own inverse. Intersecting (23) with $M$ therefore gives

$$
\sum_iP_i\cdot(M+j_i^*M)
+(U_-+U_+)\cdot M
+2(\lambda-1)(B_-+B_+)\cdot M
=16(Q_-+Q_+)\cdot M.
\tag{24}
$$

All terms on the left are nonnegative. The first term is at least $S\cdot M$, since each $j_i^*M$ is positive definite and every $P_i$ is nef. Hence, putting $D=S+U_-+U_+$,

$$
D\cdot M\le16(Q_-+Q_+)\cdot M.
\tag{25}
$$

The form $I$ represents the integral class $H_*$. Equations (13)–(14) give

$$
(Q_-+Q_+)\cdot I
=2+\frac{\deg f+\deg g}{4}
\le\frac{25}{4}.
\tag{26}
$$

Using both comparisons in (16), and nonnegativity of intersection between semipositive forms, yields

$$
D\cdot H_*
\le46656\,D\cdot M
\le46656\cdot16\cdot19\cdot\frac{25}{4}
=88\,646\,400.
\tag{27}
$$

This proves (8).

## Scope of the control

Every actual irreducible centre or defect curve has positive integral degree against $H_*$. Thus (8) bounds their total multiplicity, including square-zero elliptic curves. It also bounds the pulled-back discriminant divisors. Since $H_*^2=2$, Hodge index and adjunction on $A$ give

$$
D^2\le\frac{(D\cdot H_*)^2}{2},
\qquad
\sum_C m_C\bigl(g(\widetilde C)-1\bigr)
\le\frac{D^2}{2},
\tag{28}
$$

for the irreducible decomposition $D=\sum_Cm_CC$. Singular curve normalizations satisfy the displayed genus inequality because their geometric genus is at most their arithmetic genus.

The theorem is a uniform geometric bound in the stated conic branch. It does not rely on treating a fibre-square inequality as ampleness, on an arbitrary blowdown presentation, or on a constant polarization transported through all links. Its inputs are the actual polarized endpoint cancellation, the exact conic discriminant identity, and the integral elliptic homomorphisms in (12). Cases with $f=0$ or $g=0$, or with $Q_-=Q_+$ up to scale, are outside this eigenform proof.
