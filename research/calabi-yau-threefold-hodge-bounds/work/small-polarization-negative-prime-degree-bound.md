# Negative-prime degree for a small polarization

Date: 2026-10-25. Scope corrected: 2026-10-27. Status: conditional geometric bound, pending separate mathematical review. A small nef-big polarization of bounded Chern degree controls the polarization degree of negative-Chern primes satisfying the endpoint condition below, without assuming that the polarization is a minimum. The conclusion that sufficiently large even-cover volume makes the Chern functional nonnegative on the entire pseudoeffective cone requires this condition for every negative prime. The local self-intersection estimate and the nef-scaling identities retain their independent scope. No Chern-cap transport to an unrestricted minimum on another nef model is proved.

## Result

Let $U$ be a smooth strict projective Calabi–Yau threefold and let $L$ be an integral nef-big divisor. Assume that the full-ring ample-model morphism of $L$ is small and that $e(U)\ne0$. Put

$$
m=c_2(U)L.
\tag{1}
$$

The [small-contraction zero-Chern lemma](even-cover-positive-chern.md#small-contraction-lemma) implies $m>0$. Fix a prime divisor $E\subset U$ with $c_2(U)E<0$. Assume the **endpoint condition** from the [corrected negative-prime theorem](negative-chern-prime-short-path.md#result) for the $E$-negative programs used to complete the nef-scaling steps below: their primitive endpoints are type II, normal type III, or have the full smooth-centre semismooth double-cover conic geometry. It is sufficient to impose this condition on every primitive endpoint of an $E$-negative program from $U$. Under this condition,

$$
\boxed{L^2E\le\frac94m^2.}
\tag{2}
$$

The proof uses the accepted smooth negative-prime program and the floor and cube bounds supplied by the stated endpoint condition. Generic transverse type $A_1$ or $A_2$ alone does not supply that condition; arbitrary vertically nonnormal endpoints remain outside this proof. The argument changes the polarization along the actual rational segment $L+tE$, retaining nefness by flopping only curves on which the current polarization has degree zero. No freeness of $|L|$, involution invariance of $E$, minimum property of $L$, or assumption that $E$ is already primitive is needed.

For the [actual even-scroll cover](even-scroll-cover-reduction.md), write

$$
U=X^{\dagger},\qquad L=H^{\dagger},\qquad
L^3=2V,\qquad m=c^{\dagger}\in\{4,8,\ldots,36\}.
$$

For a negative prime satisfying the endpoint condition, the cover's inherited polarization-degree floor gives the sharper consequence

$$
\boxed{
c_2(U)E<0\quad\Longrightarrow\quad
V\le\frac{27m^2-m}{4}+12\le8751.
}
\tag{3}
$$

If every negative-Chern prime on this carried model satisfies the endpoint condition, consequently

$$
\boxed{
V>8751\quad\Longrightarrow\quad
c_2(U)D\ge0
\text{ for every }D\in\overline{\operatorname{Eff}}^{\,1}(U).
}
\tag{4}
$$

The condition on every negative prime is necessary for the asserted conclusion (4) by this proof. Without it, (3) only excludes the covered negative primes when $V>8751$. Even under the condition, (4) concerns the Chern functional on the original carried nef model and is not asserted on all its flop models.

## Nef scaling along one negative prime

Fix a prime $E$ with negative Chern degree satisfying the endpoint condition. The [negative-prime theorem](negative-chern-prime-short-path.md#the-negative-prime-program) then gives, on every smooth model reached before its contraction,

$$
c_2E\in\{-6,-4,-2\},\qquad E^3\le9.
\tag{5}
$$

An $E$-negative flop lowers $c_2E$ by a positive even integer. There can therefore be at most two such flops. We use that program with nef scaling, retaining the notation $L_j,E_j$ for strict transforms on a smooth model $U_j$.

Start with $P_0=L$ and parameter $t_0=0$. On a model where

$$
P_j(t_j)=L_j+t_jE_j
\tag{6}
$$

is nef, increase $t$ while $P_j(t)$ remains nef, stopping earlier if its Chern pairing reaches zero. Every such class is big: $L_j$ remains big movable and $tE_j$ is effective. Since $c_2(U_j)E_j\le-2$, the nef interval has a finite endpoint.

At a nef boundary before the zero-Chern stopping point, take an $E_j$-negative extremal ray on which $P_j(t)$ vanishes. This boundary and its parameter are actual and rational. Here is an explicit justification even when the starting class is only nef and big. Choose a small rational $\varepsilon>0$ for which $(U_j,\varepsilon E_j)$ is klt. The [cone and contraction theorem, Fujino, Theorem 5.4](https://www.math.nagoya-u.ac.jp/~fujino/lecture9.pdf), supplies rational curves generating the $E_j$-negative rays with

$$
0<-E_jC\le6/\varepsilon.
\tag{7}
$$

After fixing a Cartier denominator for the rational class in (6), its intersection with each such curve lies in a fixed discrete subgroup of $\mathbf Q$. On any bounded parameter interval, the possible critical ratios are therefore a finite set. The first boundary is attained at one of these rays. The same argument handles a ray already null at $t_j$.

Its contraction is birational because the supporting class $P_j(t)$ is big. Its exceptional locus is contained in $E_j$, since an effective Cartier divisor has nonnegative intersection with a curve outside its support. If the contraction is divisorial, its exceptional prime is $E_j$, and the process stops. If it is small, perform the accepted smooth flop. The class $P_j(t)$ descends through that contraction, so its transform is nef and its Chern pairing is unchanged. Continue with the same parameter $t$ on the new model.

There are at most two small steps by (5). Between them the Chern pairing has derivative $c_2(U_j)E_j\le-2$, and it is continuous at each step. Thus every carried nef class satisfies

$$
\boxed{
0\le c_2(U_j)P_j(t)\le m-2t,
\qquad 0\le t\le\frac m2.
}
\tag{8}
$$

The displayed Chern value is that of the current nef class on the current model. The strict transform $L_j$ itself need not remain nef, and its displayed Chern value need not remain $m$.

## Only the selected prime can become exceptional

We next remove the possible zero-Chern stop before exposing $E$.

Let $F\ne E$ be any prime on the original $U$, and let $F_j$ be its strict transform. Choose $k$ such that $|kL|$ gives the full ample-model morphism. Smallness implies that the restriction of this section system to $F$ has two-dimensional image. Flops preserve the section space and the rational map on a common dense open subset, so the restricted section system of $kL_j$ on $F_j$ still has two-dimensional image. In particular

$$
L_j|_{F_j}\text{ is big}.
\tag{9}
$$

This assertion does not require $F_j$ to be normal: one may pull the restricted system to a resolution of its normalization. Since $F_j\ne E_j$, the Cartier restriction $E_j|_{F_j}$ is effective. Hence

$$
P_j(t)|_{F_j}=L_j|_{F_j}+tE_j|_{F_j}
\text{ is big}.
\tag{10}
$$

For a nef $P_j(t)$, equations (9)–(10) imply $P_j(t)^2F_j>0$. Therefore the full ample model of $P_j(t)$ can contract no prime other than $E_j$.

Suppose now that the process reaches $c_2(U_j)P_j(t)=0$. If $E_j$ is not exceptional for that ample model, the model is small. Apply the [small-contraction zero-Chern lemma](even-cover-positive-chern.md#small-contraction-lemma) to a Cartier multiple of $P_j(t)$. It gives $e(U_j)=0$, contrary to $e(U_j)=e(U)\ne0$, since smooth flops preserve the Hodge numbers.

Thus the zero-Chern stop already makes $E_j$ exceptional. In every case the process reaches a smooth model $U_*$ and a rational nef-big class

$$
P=L_*+tE_*,\qquad
P^2E_*=0,\qquad
c_2(U_*)P\le m-2t,\qquad t\le m/2.
\tag{11}
$$

There is no need to apply the classification of divisorial Chern-null contractions, or to assume that their ample model is small. Smallness was used only in the case where no prime had yet become exceptional.

## A localized self-intersection bound

For any smooth crepant source $W$ of a projective canonical $K$-trivial threefold, let $P$ be a rational nef-big class and let $G$ be a prime exceptional for its ample model. Then

$$
\boxed{-PG^2\le2c_2(W)P.}
\tag{12}
$$

If $G$ maps to a point, its intersection with a general ample-model surface slice is empty, so $PG^2=0$. Otherwise let $\Gamma$ be its image curve. On a general transverse surface slice, the restriction of $G$ is a reduced sum of $k$ exceptional $(-2)$-curves in an ADE resolution. Its negative self-intersection is at most $2k$, because intersections between distinct components are nonnegative. This description allows monodromy and a nonnormal $G$; the number $k$ counts geometric components on the slice.

Write $N$ for the full transverse ADE rank and $A$ for the descended rational ample class. Then $k\le N$ and

$$
-PG^2\le2k\,A\Gamma\le2N\,A\Gamma
\le2c_2(W)P.
\tag{13}
$$

The last inequality is the [general orbifold localization formula](minimum-selector-exceptional-curve-rank.md#localization-in-the-required-generality): the charge of that curve is $(N+1-|G_{\Gamma}|^{-1})A\Gamma>N A\Gamma$, and the other curve charges and orbifold Chern term are nonnegative. A sufficiently divisible Cartier multiple of $P$ gives the surface slice; division by its multiplier proves (12) for rational $P$.

This argument does not assume that a primitive contraction centre maps with degree one to the centre of the full ample model. It works directly with the geometric ADE configuration of the latter. In particular, (12) does not use the negative-prime endpoint condition; that condition is used separately for the uniform cube bound in (5).

## Returning to the original polarization degree

At an $E$-negative flop with oriented curve functional $\eta$, the mixed cubic formula is

$$
(L_{j+1})^2E_{j+1}
=(L_j)^2E_j-\sum_{d\ge1}n_d d^3(L_j\eta)^2(E_j\eta)
\ge(L_j)^2E_j,
\tag{14}
$$

where $n_d\ge0$ and $E_j\eta<0$. Nefness of $L_j$ is not used: the other factor is a square. These are the accepted smooth flop coefficients used in the negative-prime theorem. Hence

$$
L^2E\le L_*^2E_*.
\tag{15}
$$

Using (5), (11), and (12), we obtain

$$
\begin{aligned}
L^2E
&\le(P-tE_*)^2E_*\\
&=-2tPE_*^2+t^2E_*^3\\
&\le4t\,c_2(U_*)P+9t^2\\
&\le4t(m-2t)+9t^2\\
&=4mt+t^2\\
&\le\frac94m^2.
\end{aligned}
\tag{16}
$$

The last expression increases for $0\le t\le m/2$, and its endpoint value is $9m^2/4$. This proves (2).

## Even-cover consequence and selection scope

For the actual cover, the birational-polarization theorem gives

$$
r=h^0(X,H)=\frac V3+\frac m{12}-1,
\qquad
L^2E\ge r-3=\frac V3+\frac m{12}-4
\tag{17}
$$

for every prime $E\subset U$. Also $e(U)\equiv2\pmod4$, and the ample model of $L$ is small. Combining (2) with (17) yields

$$
V\le\frac{27m^2-m}{4}+12
\tag{18}
$$

whenever a negative-Chern prime satisfying the endpoint condition exists. The right side increases for $m\ge4$ and equals $8751$ at $m=36$, proving (3) in that scope. If the endpoint condition covers every negative prime, then above this threshold every effective prime has nonnegative Chern degree. Linearity and continuity then prove (4) for the closed pseudoeffective divisor cone. For $m=4$ and $m=8$, the respective thresholds are $119$ and $442$; under the same covering condition, Chern nonnegativity on the whole pseudoeffective cone holds throughout the present $V\ge730$ cover branch in those two cases. Without that condition, a negative prime in the uncovered vertical-nonnormal branch is not excluded by these thresholds.

Whenever the stated Chern nonnegativity conclusion holds, one concrete consequence on this same model is that removing an effective fixed divisor cannot increase the displayed Chern degree. If $D$ is integral nef-big with $c_2(U)D\le36$ and $|D|=|M|+N$ has a nonzero big moving part, then

$$
0\le\kappa(M)\le c_2(U)M
=c_2(U)D-c_2(U)N\le36.
\tag{19}
$$

The first comparison uses the accepted Chern decrease to a smooth nef endpoint. Thus the negative fixed-prime obstruction is absent for such a removal performed on the carried model.

The unrestricted minimum might require another nef model, where the original Chern functional and polarization-degree floor need not represent the transported geometry. Nor is every smaller-volume movable class obtained by subtracting an effective divisor from $L$. Consequently the conditional conclusion (4) and implication (19) do not identify a cap-constrained selector with the unrestricted minimum. The degree bound applies to the covered negative-prime class; the resulting pseudoeffective Chern nonnegativity requires that class to contain every negative prime on the carried model.

When the stated Chern nonnegativity is available, the [section-atomic selector continuation](bounded-chern-section-atomic-selector.md) proves that it persists under $L$-null flops and gives an atomic nef-big selector with Chern cap thirty-six after at most eighteen selected-class negative flops. That selector is small above volume 138 and birational above volume 2197. For the actual even cover, the same note gives an independent shortcut using its eigenspaces: failure of atomicity of the original $L$ already produces a fibred model or a movable divisor of volume at most twelve, without using (4) or requiring $V>8751$. That atomicity shortcut survives the present correction; actual minimum transport and finite base remain unproved.
