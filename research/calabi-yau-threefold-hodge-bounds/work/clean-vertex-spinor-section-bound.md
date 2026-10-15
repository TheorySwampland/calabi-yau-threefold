# Global section bound for a clean vertex spinor pair

Date: 2026-10-16. Status: new deduction, pending separate review. This note combines the established local defect sequences with the new primitive canonical-four-section theorem. It gives exact global-generation criteria and bounds the moving projection degree; the companion [primitive degree theorem](clean-vertex-primitive-degree-bound.md) then bounds the original degree.

## Result

Use the setup of [the clean vertex defect calculation](clean-vertex-spinor-defect.md): $X$ is a smooth strict complex projective Calabi–Yau threefold, $\operatorname{Pic}(X)=\mathbf ZH$ with $H$ primitive and very ample, and a containing rank-six quadric meets $X$ in a finite reduced clean vertex scheme $Z=Z_+\sqcup Z_-$. Write

$$
d=H^3,\quad c=c_2(X)H,\quad r=h^0(X,H),\quad
n_\pm=|Z_\pm|,\quad N=n_++n_-.
$$

The reflexive spinor hulls $E,F$ have determinant $H$ and exact sequences

$$
0\to F^*\to\mathcal O_X^4\to E\to\mathcal O_{Z_+}\to0,
\qquad
0\to E^*\to\mathcal O_X^4\to F\to\mathcal O_{Z_-}\to0.
\tag{1}
$$

Set

$$
k=\frac{d-N}{4},\qquad
u=h^0(E)-4,\qquad v=h^0(F)-4.
$$

The [canonical-four-section theorem](clean-vertex-canonical-section-bound.md) proves $k\in\mathbf Z_{>0}$ and that the canonical images in (1) have exactly four global sections. Then

$$
\boxed{n_+\ge3u,\qquad n_-\ge3v.}
\tag{2}
$$

Moreover,

$$
h^2(E)=v,\qquad h^2(F)=u,\qquad h^3(E)=h^3(F)=0,
\qquad h^1(E)=h^1(F)=:b.
\tag{3}
$$

Define the nonnegative integers

$$
w_+=n_+-3u,\qquad w_-=n_--3v,\qquad
a=r-4,\qquad t=d-3a.
$$

They satisfy the exact identity

$$
\boxed{k+3b+w_++w_-=t.}
\tag{4}
$$

Since $c-2d=48-4t$, the branch $c\ge2d$ forces

$$
1\le k\le t\le12,\qquad b\le3,
\qquad d-N=4k\le48.
\tag{5}
$$

Thus the moving volume of projection from the vertex is uniformly bounded in this branch. Equivalently, without assuming $c\ge2d$, the section estimate gives

$$
c\le d+N+48.
\tag{6}
$$

Full global generation of $E$ or $F$ is not assumed. Its exact criterion is a base-point question for a divisor on a connected smooth curve, described below.

## Cohomology with the point defect retained

Put $E'=\ker(E\to\mathcal O_{Z_+})$ and $F'=\ker(F\to\mathcal O_{Z_-})$. The canonical-four-section theorem gives

$$
h^0(E')=h^0(F')=4,
\qquad H^0(E^*)=H^0(F^*)=0.
$$

Taking cohomology of $0\to F^*\to\mathcal O_X^4\to E'\to0$ and its counterpart gives

$$
H^1(E^*)=H^1(F^*)=0.
\tag{7}
$$

Serre duality identifies $H^3(F^*)$ with $H^0(F)^*$. The map $H^3(F^*)\to H^3(\mathcal O_X^4)$ is dual to the injection of the four canonical sections into $H^0(F)$, and hence is surjective. Since $H^2(\mathcal O_X)=0$, this proves

$$
h^2(E')=h^0(F)-4=v,\qquad H^3(E')=0.
$$

The quotient $E/E'$ has dimension zero, so the same assertions hold for $E$. Exchanging the two sheaves proves the other half of (3). The defect formula gives equal Euler characteristics,

$$
\chi(E)=\chi(F)=\frac{c-d}{12}+\frac N4=r-k.
$$

Consequently $h^1(E)=h^1(F)=b$ and

$$
r-k=4+u+v-b,\qquad a=k+u+v-b.
\tag{8}
$$

The evaluation maps at the exceptional point quotients have images

$$
\mathcal A_+=\operatorname{im}\bigl(H^0(E)\to H^0(\mathcal O_{Z_+})\bigr),
\qquad
\mathcal A_-=\operatorname{im}\bigl(H^0(F)\to H^0(\mathcal O_{Z_-})\bigr).
$$

Their dimensions are exactly $u$ and $v$. Indeed, their kernels are $H^0(E')$ and $H^0(F')$. The canonical sections already generate $E$ away from $Z_+$ and $F$ away from $Z_-$. Therefore $E$ is globally generated precisely when every coordinate projection of $\mathcal A_+$ is nonzero, and the analogous assertion holds for $F$. Surjectivity onto the entire direct sum of point quotients is unnecessary.

## Serre curve and principal part

Choose a general section of $F$ in its canonical four-dimensional subspace. Its zero construction gives

$$
0\longrightarrow\mathcal O_X\longrightarrow F\longrightarrow I_C(H)\longrightarrow0,
\tag{9}
$$

where $C$ is a smooth curve containing $Z_+$ and avoiding $Z_-$. Here is why the established local model suffices. Away from the finite defect set, the canonical sections generate a vector bundle, so a general section has smooth zero curve. At a point of $Z_-$, the locally free sheaf $F$ has canonical evaluation rank one; a general section is nonzero there. At a point of $Z_+$, its local module is

$$
M=\operatorname{coker}\bigl(R\xrightarrow{(x,y,z)}R^3\bigr).
$$

A general section can be represented, after a change of basis, by the third basis vector. The quotient is the ideal $(x,y)$, so the curve is smooth through that point. Since $c_2(F)H=2k+n_+>0$, the curve is nonempty.

Twisting (9) by $-H$ and using $F(-H)=F^*$, Kodaira vanishing, and (7), gives

$$
H^0(C,\mathcal O_C)/\mathbf C\simeq H^1(I_C)\simeq H^1(F^*)=0.
$$

Thus $C$ is connected and hence integral.

Dualizing (9) shows that its extension class is a section of $\omega_C(-H)$ whose cokernel is $\mathcal E xt^1(F,\mathcal O_X)=\mathcal O_{Z_+}$. It follows that its divisor is exactly the reduced divisor $Z_+$ on $C$, and

$$
\omega_C\simeq\mathcal O_C(H)(Z_+).
\tag{10}
$$

Kodaira vanishing also identifies the global extension group as

$$
\operatorname{Ext}^1_X(F,\mathcal O_X)
\simeq H^0(C,\mathcal O_C(Z_+))/\mathbf C\sigma,
\tag{11}
$$

where $\sigma$ is the distinguished section with divisor $Z_+$. Indeed, $\operatorname{Ext}^1_X(I_C(H),\mathcal O_X)=H^0(\omega_C(-H))$, and applying $\operatorname{Hom}_X(-,\mathcal O_X)$ to (9) quotients this space by the given extension class.

There is a compatible identification

$$
H^0(E)/\mathbf C^4\simeq\operatorname{Ext}^1_X(F,\mathcal O_X).
\tag{12}
$$

To see this, apply global $\operatorname{Hom}(-,\mathcal O_X)$ to $0\to E^*\to\mathcal O_X^4\to F'\to0$. Its first extension group is the cokernel of $\mathbf C^4\to H^0(E)$. The point quotient $F/F'$ has vanishing global $\operatorname{Ext}^1$ and $\operatorname{Ext}^2$ against $\mathcal O_X$ on the smooth threefold, so $\operatorname{Ext}^1(F',\mathcal O_X)=\operatorname{Ext}^1(F,\mathcal O_X)$.

Localization of these identifications makes the evaluation image $\mathcal A_+$ the image of the principal-part map

$$
H^0(C,\mathcal O_C(Z_+))
\longrightarrow H^0(Z_+,\mathcal O_C(Z_+)|_{Z_+}),
\tag{13}
$$

up to the one-dimensional identifications at the individual points. Its kernel is $H^0(\mathcal O_C)=\mathbf C\sigma$. Hence

$$
h^0(C,\mathcal O_C(Z_+))=u+1.
\tag{14}
$$

In particular, $E$ is globally generated if and only if the complete linear system $|Z_+|$ on this curve has no base point. Outside $Z_+$ the section $\sigma$ already does not vanish, so this is exactly the full-support condition on (13). The construction with a general canonical section of $E$ exchanges $Z_+,u,F$ with $Z_-,v,E$.

## Castelnuovo estimate

Let $n=n_+$ and retain the curve $C$ from (9). Its very ample line bundle $M=\mathcal O_C(H)$ has

$$
\deg M=2k+n,\qquad g(C)=k+n+1,\qquad
h^0(M)=k+u+1.
\tag{15}
$$

The first equality is the second-Chern formula, the second is (10), and the third is curve Riemann–Roch together with (14).

If $u=0$, the desired inequality $n\ge3u$ is immediate. Suppose $u\ge1$. Clifford's theorem applies to $\mathcal O_C(Z_+)$, whose residual bundle is the very ample $M$, and gives $n\ge2u$. Suppose for contradiction that $n\le3u-1$, and write

$$
s=k+u\ge2,\qquad \alpha=n-2u,
\qquad 0\le\alpha\le u-1\le s-2.
$$

The complete system $|M|$ embeds $C$ nondegenerately in $\mathbf P^s$ with degree $2s+\alpha$. Castelnuovo's genus bound in this range is

$$
g(C)\le s+2\alpha+1.
\tag{16}
$$

This follows from the usual division $\deg C-1=q(s-1)+\varepsilon$: here $q=2$, except at $\alpha=s-2$, where $q=3,\varepsilon=0$ gives the same value. But (15) gives

$$
g(C)=s+u+\alpha+1>s+2\alpha+1,
$$

a contradiction. Therefore $n_+\ge3u$. Applying the same argument to the other Serre curve proves $n_-\ge3v$.

## Finite parameter reduction

The definitions and (8) now give

$$
\begin{aligned}
d&=4k+N=4k+3u+3v+w_++w_-,\\
3a&=3k+3u+3v-3b.
\end{aligned}
$$

Subtracting proves (4). Since $k>0$ and all other terms on its left are nonnegative integers, $c\ge2d$ implies all assertions in (5). Equivalently, (2) and Riemann–Roch give

$$
\frac{c-d}{12}+\frac N4
=4+u+v-b\le4+\frac N3,
$$

which is (6).

This calculation does not force the divisor systems $|Z_\pm|$ to be base-point-free. It replaces the unresolved global-generation assertion with exact point-support criteria and a bounded moving degree. The [companion plane-count argument](clean-vertex-primitive-degree-bound.md) uses that bounded moving degree to bound the number of exceptional planes, including normalization branches of a nonnormal image, and thereby obtains a uniform bound for $d$ in this clean finite-intersection class.
