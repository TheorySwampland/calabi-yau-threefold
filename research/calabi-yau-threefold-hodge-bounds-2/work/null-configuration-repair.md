# Repair of a whole reduced null fibre

Date: 2026-10-28. Starting state: bd9e8da. Status: a new conditional construction with a complete derivation, pending separate mathematical review. The operation blows up every attached curve in the actual fibre and changes the moving class. It produces both global nef conditions, including at an E5 endpoint.

The companion [null-cycle-principalization.md](null-cycle-principalization.md) supplies the ideal calculation and projection criterion. The new argument here proves the global E5 nefness which that companion retained as an additional gate. The ruled-surface intersection lemma is inherited from [positive-charge-repair.md](positive-charge-repair.md#the-ruled-surface-calculation); its isolated-fibre hypothesis is replaced here by a calculation on the entire fibre.

## Hypothesis and resulting operation

Let $T$ be a smooth projective threefold birational to a smooth strict Calabi–Yau threefold. Fix the effective canonical divisor $K_T^\Omega$ of the transported volume form. Suppose that
$$
f:T\longrightarrow Y
$$
is a single Mori point contraction of type E3, E4, or E5, with exceptional divisor $E$. The relevant data are
$$
K_T=f^*K_Y+a_EE,\qquad
(a_E,E^3)=
\begin{cases}
(1,2),&\mathrm{E3/E4},\\
(1/2,4),&\mathrm{E5}.
\end{cases}
\tag{1}
$$
Thus $E$ is respectively a smooth quadric, a quadric cone with smooth ambient blowup, or a plane with normal bundle $\mathcal O_{\mathbf P^2}(-2)$. These are the standard smooth-threefold contractions in [Clemens–Kollár–Mori, §5.5](https://www.numdam.org/issue/AST_1988__166__1_0.pdf#page=33).

Assume the following global data.

* $M=f^*M_0$, where $M_0$ is a generated nef-big Cartier divisor on $Y$.
* $N_0=K_Y+M_0$ is nef. It is then big because $K_Y^\Omega=f_*K_T^\Omega$ is effective.
* For the actual complete morphism $\phi_M:T\to V\subset\mathbf P(H^0(T,M)^*)$ and $z=\phi_M(E)$, its **entire scheme fibre** is
$$
\phi_M^{-1}(z)=E\cup C_1\cup\cdots\cup C_s
\tag{2}
$$
as a reduced scheme, where $s\ge1$. Each $C_i$ is smooth, the $C_i$ are pairwise disjoint, none is contained in $E$, and they meet $E$ transversely at its smooth points. There are no further components or embedded points.

Write
$$
r_i=E C_i\ge1,\qquad t=\sum_i r_i,\qquad
k_i=K_TC_i,\qquad
n_i=\deg N_{C_i/T}=2g(C_i)-2-k_i.
$$
Blow up all the curves:
$$
g:W=\operatorname{Bl}_{\coprod C_i}T\longrightarrow T,
\qquad F_i=\operatorname{Exc}_i(g).
$$
Define the integral divisors
$$
Z=g^*E+\sum_iF_i,\qquad
P=g^*M-Z,\qquad
D=K_W+P.
\tag{3}
$$

**Theorem.** Under these hypotheses, $P$ is generated and $D$ is globally nef. If $P$ is big, $(W,D)$ is a smooth integral admissible pair: both $D$ and $D-K_W=P$ are nef-big. Its objective is
$$
\boxed{
D^3=
\begin{cases}
\operatorname{vol}_T(K_T+M),&\mathrm{E3/E4},\\
\operatorname{vol}_T(K_T+M)-\frac12,&\mathrm{E5}.
\end{cases}}
\tag{4}
$$
Consequently an actual comparison $\operatorname{vol}_T(K_T+M)<\nu_{\mathrm{old}}$ gives a strict decrease from $\nu_{\mathrm{old}}$. In E5 the weak comparison $\operatorname{vol}_T(K_T+M)\le\nu_{\mathrm{old}}$ already suffices.

Bigness holds in each of these produced sectors:

* The complete $M$-map is birational.
* E3/E4 has $t=1$ and $h^0(T,M)\ge5$.
* E5 has $1\le t\le3$ and $h^0(T,M)\ge8-t$.
* On the normal ample model of $M$, the actual point ideal twisted by its descended polarization is generated, with the same whole reduced fibre.

The last condition is stronger than generation of a point ideal pulled back from the raw projective image. The proof below keeps them separate.

## Principalizing the complete fibre ideal

Let $C=\coprod C_i$. At an intersection point, take coordinates with $E=(x=0)$ and $C=(y=z=0)$. Transversality gives
$$
I_{E\cup C}=I_E\cap I_C
=\mathcal O_T(-E)I_C.
\tag{5}
$$
The same identity holds away from the intersections. By (2), this is the actual pulled-back image-point ideal.

The hyperplanes through $z$ generate $I_z\otimes\mathcal O_V(1)$ on the embedded image $V$, including if $V$ is nonnormal. Pulling back their evaluation and then blowing up $C$ proves
$$
I_z\mathcal O_W=\mathcal O_W(-Z),
\qquad
P\text{ is generated}.
\tag{6}
$$
No extra generation assumption on a normal model has been used here. The ordinary smooth-curve blowup formula gives
$$
K_W=g^*K_T+\sum_iF_i,\qquad
\boxed{D=g^*(K_T+M-E).}
\tag{7}
$$
The equality of the curve-extraction costs and their canonical discrepancies is the essential feature of this operation.

The full section space has
$$
h^0(W,P)=h^0(T,M)-1.
\tag{8}
$$
Indeed $g_*\mathcal O_W(-Z)=I_{\phi_M^{-1}(z)}$, and a section of $M$ vanishes on this fibre exactly when its value at $z$ is zero.

## Contact budget and the remaining positive cube

Put $c_E=E^3$ and $w=M^3$. Since every component of $Z$ maps to the point $z$, all mixed intersections of $g^*M$ with $Z$ vanish. With $\widetilde E=g^*E$, the smooth-curve blowup formula yields
$$
\begin{aligned}
P^2\widetilde E&=c_E-t,\\
P^2F_i&=\beta_i:=-n_i-2r_i
=k_i-2g(C_i)+2-2r_i,\\
Z^3&=(c_E-t)+\sum_i\beta_i,\\
P^3&=w-Z^3.
\end{aligned}
\tag{9}
$$
For the second line, $F_i=\mathbf P(N_{C_i/T}^*)$ has tautological class $\xi_i$ with $\xi_i^2=-n_i$, and
$$
P|_{F_i}=\xi_i-p_i^*(E|_{C_i}).
$$
Thus nefness of $P$ forces
$$
\boxed{t\le c_E,\qquad
k_i\ge2g(C_i)-2+2r_i.}
\tag{10}
$$
There are at most two transverse contacts in E3/E4 and at most four in E5. The normal-degree contributions $\beta_i$ remain in the cube; they have not been discarded.

The resolved $P$-map is projection of the actual complete image $V$ from $z$. If its image had dimension two, a general projection fibre would be the entire line through $z$, so $V$ would be covered by these lines. In particular, when the complete $M$-map is birational, $V$ is birational to the nonuniruled $T$, and this is impossible. Hence $P$ is big in that sector. This argument requires no normality of $V$.

For the section-count criteria, suppose $P^3=0$. When $P^2\widetilde E>0$, the projected image is a surface dominated by $\widetilde E$, so restriction injects $H^0(W,P)$ into $H^0(\widetilde E,P|_{\widetilde E})$. In E3/E4 with $t=1$, the latter is the quadric hyperplane system through one smooth point and has dimension three. Equations (8)–(9) therefore contradict $h^0(T,M)\ge5$. In E5 with $t\le3$, it is the system of plane conics through $t$ distinct points and has dimension $6-t$; this contradicts $h^0(T,M)\ge8-t$.

For the normal-model criterion, write $M=h^*H$ on its normal ample model $B$, with $h$ birational and $H$ ample generated. If $I_bH$ is generated on $B$, the complete $H$-map is finite and its entire scheme fibre over the image of $b$ is the single reduced point $b$. Its finite direct-image algebra then has one-dimensional fibre, so Nakayama implies that the map has degree one. The complete image is therefore birational to nonuniruled $B$, and the preceding projection argument applies. This is the argument in [the companion note](null-cycle-principalization.md#point-ideal-generation-on-the-normal-model-forces-a-big-projection).

Without one of these criteria, the maximal-contact cases $t=2$ for E3/E4 and $t=4$ for E5 can still have a cone image. No exclusion of every such case is asserted.

## Global nefness in E3 and E4

In these two types, (1) and (7) give
$$
D=g^*f^*N_0.
\tag{11}
$$
Thus $D$ is globally nef-big. Moreover
$$
K_T+M=f^*N_0+E,\qquad
\operatorname{vol}_T(K_T+M)=N_0^3=D^3.
$$
The positive exceptional summand changes neither the section-ring volume nor the target adjoint. Once $P$ is big, this is the desired admissible pair.

## Global nefness in E5

Now put
$$
P_0=M-E,\qquad D_0=K_T+P_0=f^*N_0-\frac12E.
\tag{12}
$$
The divisor $D_0$ is Cartier on smooth $T$, and (7) says $D=g^*D_0$.

First, $P_0$ is nonnegative on every integral curve other than the finitely many $C_i$. For such a curve $\Gamma$, its strict transform gives
$$
P_0\Gamma=P\widetilde\Gamma+\sum_iF_i\widetilde\Gamma\ge0.
\tag{13}
$$
On $C_i$, instead, $P_0C_i=-r_i$. These finite negative curves are not ignored.

The nef target adjoint and (10) imply
$$
k_i-\frac{r_i}{2}=f^*N_0C_i\ge0,\qquad
k_i\ge2g(C_i)-2+2r_i.
\tag{14}
$$
Together they force $k_i\ge r_i$. For $r_i\ge2$ the second inequality suffices; for $r_i=1$ the first and integrality suffice. Hence
$$
\boxed{D_0C_i=k_i-r_i\ge0\quad\text{for every }i.}
\tag{15}
$$

Suppose $D_0$ were not nef. Normalize the closed cone of curves by any ample divisor. This gives a compact convex slice, so a negative minimum of $D_0$ is attained at an extreme point. By (13), every $P_0$-negative extremal ray is one of the finitely many rays generated by the $C_i$: the closed cone is generated by those rays and the closure of the cone spanned by the remaining curves, on which $P_0$ is nonnegative. By (15), a $D_0$-negative extremal ray therefore has $P_0\ge0$ and $K_T<0$.

Its Mori contraction is birational, since a fibre-type contraction would make $T$ uniruled. The classification of smooth-threefold contractions gives an exceptional surface $F$ of type E1 or E2–E5. It is not $E$, because
$$
D_0|_E=\mathcal O_{\mathbf P^2}(1).
$$
It must meet $E$, since otherwise (12) is nonnegative on its contracted curves.

The divisor $M|_F$ is nonzero numerically. Otherwise the generated $M$-map contracts $F$ to the same point as $E$, contrary to the whole-fibre equality (2). If $F$ is a point-type exceptional divisor, this nonzero nef restriction is ample. For a smooth quadric its two ruling classes belong to the same contracted ray, so the restriction is diagonal and positive on both; the other point types have Picard rank one. But $F\cap E$ contains an $M$-null curve. Thus $F$ cannot have point type.

It follows that $F\to B_F$ is an E1 ruled exceptional surface, a $\mathbf P^1$-bundle. Its Néron–Severi space has dimension two. The effective divisor $E|_F$ is $M|_F$-orthogonal and has
$$
(E|_F)^2=E^2F<0,
$$
because $E|_E=\mathcal O_{\mathbf P^2}(-2)$ and $F|_E$ is nonzero effective. A nonzero nef class of square zero on a rank-two ruled surface has only square-zero classes in its orthogonal line. Therefore $M|_F$ is nef-big.

The [ruled-surface calculation](positive-charge-repair.md#the-ruled-surface-calculation) now applies. There is a unique $M|_F$-null curve $S$, it is a smooth negative section, and
$$
E|_F=S
\quad\text{with multiplicity one}.
\tag{16}
$$
For completeness, if the multiplicity is $a$, the plane degree of $S$ is $q$, and $u=S_F^2<0$, the normal and adjunction identities are
$$
au=-2q,\qquad
u-q+aq^2=q^2-3q.
$$
They give $(1-a)(aq^2+2q)=0$, proving $a=1$.

Let $\ell$ be a general ruling fibre of $F$. Then $K_T\ell=-1$ and $E\ell=1$. The curve $\ell$ is not one of the finite $C_i$, so (13) gives
$$
P_0\ell=M\ell-1\ge0,\qquad
D_0\ell=M\ell-2<0.
$$
Integrality forces $M\ell=1$. Consequently
$$
f^*N_0\ell=D_0\ell+\frac12E\ell=-\frac12,
$$
contradicting nefness of $N_0$. This proves that $D_0$, and hence $D$, is globally nef.

If $P$ is big, $D=P+K_W^\Omega$ is big as well. Finally the point exceptional mixed intersections vanish, and
$$
D^3=D_0^3=N_0^3-\frac18E^3
=N_0^3-\frac12.
\tag{17}
$$
On the other hand $K_T+M=f^*N_0+\frac12E$ has volume $N_0^3$. Equations (4) and the strict objective comparison follow.

## New coverage and remaining production requirement

This gives an actual integral repair for a whole reduced transverse fibre with attached curves. In the specified sectors its moving divisor is generated and big, its adjoint is globally nef-big, and its cube strictly improves an actual preceding objective comparison. E5 no longer needs separate nefness of the rounded divisor, generation of twice the target adjoint, or isolation of the exceptional point in the moving fibre.

The hypotheses are still substantial. They require the actual unscaled generated system $M$, the **entire reduced scheme fibre** in (2), and nefness of the target adjoint $N_0$. The current arbitrary adjoint continuation has not produced all three together. Nonreduced fibres, intersecting attached curves, and higher ideal multiplicities have different canonical costs and are outside this theorem. The maximal-contact raw cone can also remain when the birational-image or normal-model criterion is unavailable.

The known Francia cycle is consistent with this scope: its attached null curve has $K_T\ell=0$ and $E\ell=1$, so $f^*N_0\ell=-1/2$. It fails the target-nefness hypothesis before the new construction applies. Thus the result does not claim repair of that unchanged conductor ring or an unrestricted bound for the adjoint minimum.
