# A produced birational canonical core in the original selector

Date: 2026-10-28. Starting state: 610b294. Status: a new same-selector point-separation construction, together with the exact extracted-boundary data of its birational canonical image; pending separate mathematical review. The inherited minimum-selector positivity and adjoint-section theorem are used at their recorded scope. No generated multiple of $H$ is substituted for the original system.

## The produced adjacent system

Let $X$ be a smooth strict projective Calabi–Yau threefold outside the fibred smooth-flop bounded sector. Let $H$ be its actual integral nef-big minimum movable-volume selector, and put $V=H^3$. For

$$
m=\lfloor V^{1/4}\rfloor\ge216,\qquad
D_m=m(m+1)(m+2),\qquad
N=\left\lfloor\frac{V-36}{D_m}\right\rfloor-1,
$$

choose the same very general points $Q$ as in the one-fewer-point construction. Set

$$
\ell=m-5,\qquad U_\ell=H^0(X,H\otimes I_Q^\ell),\qquad
A_\ell=H^0(X,H\otimes\mathcal J(\mathfrak b_{U_\ell})).
$$

**Theorem.** The rational map defined by the full space $U_\ell$ is birational. Hence the adjoint field is also the full source field:

$$
\boxed{\mathbf C(U_\ell\text{ ratios})=
\mathbf C(A_\ell\text{ ratios})=\mathbf C(X).}
\tag{1}
$$

A general pencil in $U_\ell$ has integral source trace $H$, connected geometrically integral generic surface, and a smooth generic model $Y_\ell$ with

$$
\boxed{q(Y_\ell)=0,\qquad
0<\operatorname{vol}(K_{Y_\ell})<25V^{3/4}.}
\tag{2}
$$

Its complete canonical map is birational. General members have ordinary multiplicity-$\ell$ points at every point of $Q$, and the transformed $U_\ell$-system has no base point on the first exceptional planes. Arbitrary remaining base loci and normalization corrections away from those planes are retained.

This is an actual system inside $H^0(X,H)$, not a multiple of $H$. It shows that sublinear generic canonical volume and birationality can be produced together throughout the stated minimum-selector sector. It gives no uniform bound on $V$ and no proper lower field.

## Point positivity for the precise point count

The inherited [multipoint estimate](crepant-volume-recovery.md#nefness-of-the-actual-point-divisor) is

$$
\epsilon(H;N)\ge
\min\left\{\frac{V^{1/3}}3,\
\frac{V^{1/3}(N-1)^{2/3}}N\right\}.
$$

For the present one-fewer count, $N\ge m-4$ and $V/N\ge D_m$. The first term is at least $m$ for $m\ge27$. For the second,

$$
\frac VN\left(1-\frac1N\right)^2
\ge D_m\left(\frac{m-5}{m-4}\right)^2>m^3,
$$

because

$$
(m+1)(m+2)(m-5)^2-m^2(m-4)^2
=m^3-19m^2+55m+50>0
$$

for $m\ge27$. Therefore, on $a:T=\operatorname{Bl}_QX\to X$,

$$
\boxed{P_m=a^*H-m\sum E_i\text{ is nef and big}.}
\tag{3}
$$

Bigness follows from $Nm^3<V$. This is the original point divisor; no basepoint-freeness assertion for $P_m$ is used.

The same inherited source positivity gives

$$
\epsilon(H;x)\ge s:=V^{1/3}/3
\tag{4}
$$

for every $x$ outside a fixed countable union of proper closed subsets. We will use (4) for any two distinct points in that complement, not merely for a very general independent pair.

## Two-point separation without changing the source class

Choose any distinct points $x,y$ in the complement for (4), away from $Q$, and blow up $Q\cup\{x,y\}$. On this smooth threefold consider

$$
D=\pi^*H-(m-3)\sum E_i-3E_x-3E_y.
$$

The divisors pulled back from (3) and from the one-point blowups in (4) are nef. Set

$$
\alpha=\frac{m-3}{m},\qquad
\beta=\frac3s=\frac9{V^{1/3}}.
$$

Since $V^{1/3}\ge m^{4/3}\ge6m$ for $m\ge216$, one has $\alpha+2\beta\le1$. Thus

$$
\begin{aligned}
D={}&\alpha\left(\pi^*H-m\sum E_i\right)
+\beta(\pi^*H-sE_x)
+\beta(\pi^*H-sE_y)\\
&+(1-\alpha-2\beta)\pi^*H
\end{aligned}
$$

is nef and big; the positive multiple of (3) supplies bigness.

The canonical divisor of this point blowup is $2\sum E_i+2E_x+2E_y$. Hence

$$
K+D=\pi^*H-\ell\sum E_i-E_x-E_y.
$$

Kawamata–Viehweg vanishing and the standard direct images of point ideals yield

$$
H^1(X,H\otimes I_Q^\ell I_xI_y)=0.
$$

The restriction sequence therefore gives a surjection

$$
\boxed{U_\ell\longrightarrow H_x\oplus H_y.}
\tag{5}
$$

This holds for every pair of distinct points in the fixed very-general complement. It implies birationality: a positive-dimensional general fibre would contain two such points, and a finite map of degree greater than one has a very general fibre all of whose points avoid the countable exceptional set. Both contradict (5). Separation only for an independent very general pair would not suffice for this conclusion.

Section atomicity gives no fixed prime in $U_\ell$. The adjoint-section theorem then supplies $U_\ell\subseteq A_\ell$ and identifies the complete canonical field of a general $U_\ell$-surface with the ratios of $A_\ell$. This proves (1).

## Ordinary marked jets and the actual generic surface

On the point blowup,

$$
a^*H-(\ell+1)\sum E_i
=K_T+\left(a^*H-(m-2)\sum E_i\right).
$$

The divisor in parentheses is nef and big by (3). Vanishing therefore gives $H^1(X,H\otimes I_Q^{\ell+1})=0$, and the leading-jet map is surjective:

$$
U_\ell\longrightarrow
\bigoplus_{q\in Q}H_q\otimes
\mathfrak m_q^\ell/\mathfrak m_q^{\ell+1}.
\tag{6}
$$

Thus a general member has a smooth degree-$\ell$ projective tangent cone at every marked point. Its strict transform is smooth near each first exceptional plane, and the transformed full system generates $\mathcal O_{\mathbf P^2}(\ell)$ there. This makes no assertion about its remaining base locus.

The inherited minimum-volume and section-atomicity argument gives an integral general member and a connected pencil with trace $H$. Resolving its full base ideal gives a free big moving divisor. Restriction and nef-big vanishing give $q(Y_\ell)=0$, exactly as in [the original canonical-core proof](low-degree-canonical-core.md#the-original-jet-surface-has-zero-irregularity).

The normalization-safe canonical-volume comparison applies with jet order $\ell$ and the nef divisor $a^*H-(\ell-2)\sum E_i$. It gives

$$
v_\ell:=\operatorname{vol}(K_{Y_\ell})
\le V-N\ell(\ell-2)^2.
\tag{7}
$$

Put $f_m=(m-5)(m-7)^2$. Since $N>(V-36)/D_m-2$,

$$
v_\ell<
\frac{22m^2-117m+245}{m(m+1)(m+2)}V
+36\frac{f_m}{D_m}+2f_m.
$$

The first coefficient is less than $22/(m+1)$, while $f_m<m^3$ and $V^{1/4}<m+1$. Hence

$$
v_\ell<24V^{3/4}+36<25V^{3/4}.
$$

Positivity and general type follow from the inherited big-trace pencil theorem. This proves (2) without discarding residual singularities.

## The birational image still has an extracted boundary

For the original order-$m$ system in the high-volume one-fewer construction, the source-alignment theorem proves that no genuine source prime is contracted. The same then holds for $U_\ell$ and $A_\ell$: their spaces contain the original jet space, whose sections have no common prime divisor on $X$. At a generic source-prime point the relevant linear projections are defined.

For either actual birational adjoint image satisfying this no-contracted-prime hypothesis, [the exact image theorem](birational-adjoint-image.md) retains all extracted hyperplane components. If $T$ is the normalized $A$-image, $L$ its ample hyperplane class, $w=L^3$, and $p=\dim A-1$, then

$$
L\sim S_T+D_T,\qquad 0\le D_T\le K_T,
\qquad w=P_{\rm can}^2+L^2D_T.
\tag{8}
$$

Here $K_T$ is the effective canonical Weil divisor supported on every extracted prime, with its positive discrepancy coefficient. The main canonical surface $S_T$ must not be identified with the full hyperplane section when $D_T\ne0$.

The complete discrepancy-weighted degree $\eta=L^2K_T$ satisfies

$$
\boxed{\eta\in2\mathbf Z_{\ge0},\qquad
0\le w-P_{\rm can}^2\le\eta
\le2\pi(w,p-2)-2-2w,}
\tag{9}
$$

where $\pi$ is the Castelnuovo genus bound. This follows from a smooth general two-hyperplane curve in $T_{\rm reg}$, whose genus satisfies $2g-2=2w+\eta$. It requires no rational Cartier hypothesis on $K_T$.

The full extracted support has divisorial Iitaka dimension zero, because every genuine source prime is represented on $T$. This global rigidity does not control its restriction to the generic canonical surface. The cited note gives the stronger explicit original-system estimate $\eta<864V^{3/4}$ and the narrow-strip inequality $\eta\le4(w-3p+7)$; no argument forces that narrow strip.

## What the operation does and does not supply

Relaxing five jet layers is an explicit operation on the original selector. It produces a birational canonical system with ordinary marked jets and sublinear generic canonical volume. It therefore cannot be used as an automatic way to force a proper lower field: its field is already $F$.

The exact new image datum is (8)–(9), which measures all extracted divisors rather than treating the main canonical surface as a full hyperplane section. It still does not make the whole extracted support contractible, give a smaller integral movable source class, or bound source cohomology.

On a common resolution the identity is $K_W+M_U=M_A+F$ with $0\le F\le K_W$. Even though both moving divisors are nef, $M_A-K_W=M_U-F$ need not be nef. Thus the birational adjoint image also does not automatically enter a minimization problem that requires both an integral nef divisor and its difference with the canonical divisor to be nef. The fixed part is an additional geometric condition, not an ignorable correction. No direct Hodge bound or source fibration has been produced in this batch.
