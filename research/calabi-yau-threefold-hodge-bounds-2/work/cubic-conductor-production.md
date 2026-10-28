# Cubic conductor production and an elliptic bounded sector

Date: 2026-10-28. Status: new bounded-sector theorem, relative-canonical constraint, and local obstruction beyond commit 3000d31; pending separate mathematical review. The unrestricted cubic and Calabi–Yau Hodge problems remain unresolved.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, let $F=\mathbf C(X)$, and suppose $F/K$ is a non-Galois cubic extension with a rationally connected smooth projective model of $K$. Let $L/K$ be the normal closure, with $G=S_3$ and $H=\operatorname{Gal}(L/F)=C_2$.

There are three new conclusions.

**Theorem A.** Suppose $q(L)=1$ and $A_3$ acts nontrivially on the Albanese elliptic curve of a smooth $G$-model of $L$. If $L$ is of general type and has a Gorenstein terminal minimal model, then

$$
\boxed{\operatorname{vol}(L)\le192,\qquad
\frac{\operatorname{vol}(L)}{[L:F]}\le96.}
\tag{1}
$$

Consequently these sources $X$ have a uniform Hodge bound. The Gorenstein condition concerns a minimal model, and is also satisfied if the canonical model is Gorenstein. No condition is imposed on canonicality of the finite normalization of the original $X$ in $L$.

More generally, for a terminal minimal model $Y_{\min}$ put

$$
\sigma(Y_{\min})=
\sum_{Q\in\mathcal B(Y_{\min})}
\left(r_Q-\frac1{r_Q}\right),
\tag{2}
$$

where the sum is over Reid's basket, with multiplicities. Then the same elliptic-translation sector satisfies

$$
\boxed{\operatorname{vol}(L)
\le192+\frac83\sigma(Y_{\min}).}
\tag{3}
$$

Thus uniformly bounded basket mass also suffices, with normalized cover volume at most $96+\frac43\sigma(Y_{\min})$. This derives a volume bound from a singularity condition; it does not assume a polarization or a volume bound.

**Theorem B.** Suppose the connected Stein base $C$ of the standard canonical pencil is elliptic. On a smooth equivariant model $h:Y\to C$, let $E=h_*\omega_{Y/C}$. Its Fujita decomposition has the form

$$
\boxed{E=J\oplus U,\qquad
\operatorname{rank}J=1,\quad\deg J=3,}
\tag{4}
$$

where $J$ is ample and $U$ is unitary flat. The flat local system underlying $U$ has

$$
\boxed{H^i(C,\mathbb U)=0\quad(i=0,1,2).}
\tag{5}
$$

All three global canonical forms lie in $J$. Therefore the **complete** canonical map, not only its standard subsystem, factors through the same $C$ and embeds it as a plane cubic. The positive-degree part of the relative $(2,0)$ bundle has rank one. The rank of the remaining nonunitary $(1,1)$ variation is not bounded by this statement.

**Theorem C.** A single isolated log-canonical non-klt point of a reduced half-branch pair on a smooth threefold germ can have arbitrarily large invariant degree-three resolution correction, even with branch multiplicity fixed at six. This occurs on an intrinsic canonical modification, rather than through gratuitous blowups. Nevertheless, every one of these local Gysin classes is killed by trace to the original smooth source. Isolation and multiplicity cannot bound the raw resolution conductor; a source estimate must keep only the contribution that survives trace.

## Input and distinction from the baseline

The full [entry](../ENTRY.md) and [input authority](../input/README.md) were reread. No independent review of the supplied papers or prior deductions is undertaken.

The baseline [cubic residual theorem](cubic-residual-bound.md#a-sign-bound-without-canonical-normalization) proves, in the elliptic-translation sector,

$$
(q,h^{2,0},p_g)(L)=(1,0,3),
\qquad
\chi(\mathcal O_L)=-3.
\tag{6}
$$

For the Albanese fibration it also proves $\deg E=3$ and $H^1(C,E)=0$. The [connected-pencil classification](invariant-hodge-control.md#the-connected-canonical-base) proves that an elliptic standard-pencil Stein base is this $q=1$ translation case and that its moving line bundle has degree three.

The conductor formula itself, removal of generic fibre Néron–Severi classes, and cancellation of constant summands are baseline results in [invariant-hodge-control.md](invariant-hodge-control.md). They are not counted as new conclusions here.

The external inputs for Theorem A are [Greb–Kebekus–Peternell–Taji, Theorem 1.1, printed page 1488](https://www.numdam.org/item/10.24033/asens.2414.pdf), and [Reid's threefold Riemann–Roch formula, §10.3](https://webhomes.maths.ed.ac.uk/cheltsov/quotient/pdf/reid3.pdf). The latter basket identity is also explicitly displayed in the proof of Theorem 1.7(2) of [Boundedness of threefolds of Fano type](https://intlpress.com/api/bgcloud-front/resource/pdf/volume/1806602376628826113-1806602376628826113-56a44f8f23308bbf4c7142e36802f74f.pdf); only the general terminal-threefold identity is used, not its Fano hypothesis or vanishing conclusion.

For Theorem B, use Fujita's ample-plus-unitary decomposition in the same scope as the baseline proof, as recorded in [Catanese–Dettweiler, Theorem 17](https://arxiv.org/abs/1311.3232).

## A bounded source sector from the terminal basket

Let $Y_{\min}$ be a projective terminal minimal model of $L$. Terminal singularities are rational, so (6) gives

$$
\chi(\mathcal O_{Y_{\min}})=-3.
$$

Reid's Riemann–Roch identity is

$$
24\chi(\mathcal O_{Y_{\min}})
=-K_{Y_{\min}}\cdot c_2(Y_{\min})
+\sigma(Y_{\min}).
\tag{7}
$$

Consequently

$$
K_{Y_{\min}}\cdot c_2(Y_{\min})=72+\sigma(Y_{\min}).
\tag{8}
$$

The Q-Miyaoka–Yau inequality applies because the model is projective, klt, of general type, and has nef canonical divisor. In dimension three it gives

$$
3K_{Y_{\min}}^3\le8K_{Y_{\min}}\cdot c_2(Y_{\min}).
\tag{9}
$$

The orbifold Chern classes in that theorem agree with the ordinary numerical Chern classes here: terminal threefolds are smooth in codimension two, as explicitly noted after its Theorem 1.1. Combining (8)–(9) proves (3).

If $K_{Y_{\min}}$ is Cartier, its basket correction is zero, yielding (1). A Gorenstein canonical model has a projective crepant terminalization whose canonical divisor is its Cartier pullback, so it also meets the stated condition.

The extension $L/F$ is Galois of degree two. The inherited [normalized canonical-cover volume theorem](normal-closure-volume.md#result) now bounds the Hodge sum of $X$, using (1), or (3) when the basket mass is uniformly bounded. If $\kappa(L)\le2$, the previously proved non-general-type route already applies.

The finite normalization of smooth $X$ in $L$ is always Gorenstein in the cubic case, but that does **not** make $Y_{\min}$ Gorenstein. Confusing these two models would incorrectly remove the basket term in the still-uncontrolled sector.

This proves an actual bounded source sector, including its source divisor contribution $a(X)=\frac12\dim N^1H^3(X)$ and Picard number. It does not bound raw cohomology of every resolution of $L$; those models may still acquire arbitrarily large exceptional summands.

## Rank one in the elliptic relative canonical bundle

Assume now that the connected standard-pencil base is elliptic, and keep the notation $h:Y\to C$. Write its moving divisor as $h^*A$, where $\deg A=3$. Since $K_C$ is trivial, $H^0(Y,K_Y)=H^0(C,E)$.

The two standard canonical forms are proportional on the generic fibre of $h$, by the definition of its Stein base. Their evaluation has rank one. Let $J\subset E$ be its saturation, a line subbundle. Removing common zeros of the two sections gives the base-free pencil defining $C\to\mathbf P^1_t$, of degree three. Thus

$$
\deg J\ge3.
\tag{10}
$$

The quotient $E/J$ is locally free and is a quotient of the nef bundle $E$. It is nef, so

$$
0\le\deg(E/J)=3-\deg J.
$$

Therefore $\deg J=3$.

Use Fujita's decomposition $E=A_{\rm amp}\oplus U$. A positive-degree line bundle has no nonzero map to a unitary-flat bundle, so $J$ maps into $A_{\rm amp}$. Its quotient $A_{\rm amp}/J$ is a vector bundle, is ample if nonzero, and has degree zero because $\deg A_{\rm amp}=\deg E=3$. A nonzero ample bundle on a curve has positive degree. Hence $A_{\rm amp}=J$, proving (4).

The baseline has $h^0(C,E)=3$. A degree-three line bundle on an elliptic curve has three sections, so $H^0(C,U)=0$. Holomorphic sections of a unitary-flat bundle are parallel. Thus its flat local system has no invariant vector. Duality gives no degree-two cohomology either, and the Euler characteristic of any local system on an elliptic curve is zero. This proves (5).

The unitary summand occurs as a flat subsystem of the degree-two Gauss–Manin system on the smooth locus and extends flatly over the whole elliptic base. Its contribution to the parabolic degree-one cohomology therefore vanishes. The same holds for its complex conjugate. This is a geometric cancellation beyond removing a constant summand: a nontrivial unitary system of arbitrary rank contributes zero as well.

Finally,

$$
H^0(Y,K_Y)=H^0(C,J).
\tag{11}
$$

The complete system of a degree-three line bundle embeds an elliptic curve into $\mathbf P^2$. Thus the entire canonical map factors through $h$ and has that plane cubic as image. The common fixed divisor on $Y$ may still have horizontal components; no fibration of the smooth Calabi–Yau source is inferred from this canonical map.

The remaining nonunitary variation has a single positive-degree $(2,0)$ line. This does not bound its $(1,1)$ rank, its singular-fibre conductor, or the source Gysin contribution without the additional hypothesis in Theorem A.

## One isolated lc point with unbounded elliptic conductor

The following is a local construction on the smooth threefold germ $(X,0)=(\mathbf A^3,0)$. It concerns the half-branch geometry of a double cover; no global realization as a cubic $S_3$ normal closure over a rationally connected target is asserted.

Choose a homogeneous cubic $g_3$ defining a smooth plane cubic

$$
C=\{g_3=0\}\subset\mathbf P^2.
$$

For any integer $r\ge2$, choose a sufficiently general homogeneous polynomial $h_{6+r}$ whose restriction to $C$ has simple zeros, and set

$$
B_r=\{g_3^2+h_{6+r}=0\}.
\tag{12}
$$

The branch is reduced and has an isolated singularity at the origin. Its multiplicity is six, independently of $r$.

Let $\pi:X_1=\operatorname{Bl}_0X\to X$, with exceptional plane $E$. For the strict transform $B'_r$,

$$
K_{X_1}+E+\frac12B'_r
=\pi^*(K_X+\tfrac12B_r).
\tag{13}
$$

The restriction of $B'_r/2$ to $E$ is the reduced cubic $C$. The pair $(E,C)$ is log canonical. [Inversion of adjunction](https://arxiv.org/abs/math/0511254) applied to (13) proves that $(X,B_r/2)$ is log canonical. It is klt away from the origin, while $E$ has pair log discrepancy zero. Hence

$$
\boxed{
\operatorname{lct}_0(B_r)=\frac12,\qquad
\operatorname{Nklt}(X,B_r/2)=\{0\}.}
\tag{14}
$$

Let $q:Z\to X$ be the normal double cover. Normalize its base change to $X_1$, obtaining $q_1:Z_1\to X_1$ and $\rho_1:Z_1\to Z$. Locally, with $t$ the exceptional parameter, its equation is

$$
z^2=g_3(u)^2+t^r h_{6+r}(u).
\tag{15}
$$

Near the generic point of $C$, put $u_1=z-g_3$ and $v_1=z+g_3$. Equation (15) becomes

$$
u_1v_1=t^r\cdot\text{unit},
\tag{16}
$$

a transverse $A_{r-1}$ surface singularity along the elliptic curve. At a simple zero of $h_{6+r}|_C$, the equation is instead

$$
u_1v_1=t^r s.
\tag{17}
$$

These are Gorenstein cA singularities and hence canonical. The two components above $E$ are $E_+$ and $E_-$, and

$$
K_{Z_1}=\rho_1^*K_Z-q_1^*E,
\qquad
q_1^*E=E_++E_-=\operatorname{div}(t).
\tag{18}
$$

The divisor $-q_1^*E$ is relatively ample. Therefore $Z_1\to Z$ is the canonical modification of the isolated lc singularity. The increasing transverse complexity in (16) is already present on this intrinsic partial model.

The minimal transverse resolution introduces divisors $F_1,\ldots,F_{r-1}$ ruled over $C$. It is crepant over $Z_1$, and $\operatorname{ord}_{F_j}(t)=1$. Equation (18) gives

$$
\boxed{A_Z(F_j)=0\qquad(1\le j\le r-1).}
\tag{19}
$$

The finitely many points (17) have toric resolutions; their additional exceptional surfaces are rational. The curve-supported decomposition summand persists globally along $C$ and contributes

$$
\boxed{H^1(C,\mathbf Q)(-1)^{\oplus(r-1)}}
\tag{20}
$$

in degree three. The chain local system is constant: the global labels $u_1,v_1$ distinguish the two ends, and the models (17) introduce no permutation of them around the marked points.

The deck involution sends $(u_1,v_1)$ to $(-v_1,-u_1)$, reversing the chain $F_j\leftrightarrow F_{r-j}$ while fixing $C$ pointwise. Its invariant and anti-invariant $(2,1)$ dimensions in (20) are respectively

$$
\boxed{
\left\lfloor\frac r2\right\rfloor,\qquad
\left\lfloor\frac{r-1}2\right\rfloor.}
\tag{21}
$$

Thus one isolated lc non-klt point with fixed branch multiplicity can carry arbitrarily large invariant, non-Tate resolution cohomology. Counting the points, bounding their multiplicity, or knowing log canonicity does not bound this correction.

## The source trace removes the point correction

Every divisor in (20) maps to the original point of smooth $X$. Its Gysin class consequently pushes to a class supported at that point in degree three. But

$$
H^3_{\{0\}}(X,\mathbf Q)=0.
\tag{22}
$$

Thus if $f:Y\to X$ is the resolved double-cover map, the entire summand (20), including its invariant part, lies in $\ker f_*$. The source projector

$$
\frac12 f^*f_*:H^3(Y)\longrightarrow f^*H^3(X)
\tag{23}
$$

kills it.

The same support statement holds for any resolution divisor whose image has codimension at least two in a smooth threefold: its degree-three Gysin image pushes to zero. It is therefore essential to distinguish the irregularity of exceptional surfaces from the source contribution

$$
N^1H^3(X)=
\sum_{D\subset X}
\operatorname{im}\bigl[H^1(\widetilde D)(-1)\to H^3(X)\bigr].
$$

The latter uses divisors represented on $X$. The unbounded classes in (20) do not contribute to it. This refines the interpretation of a conductor estimate: the relevant term is the part that survives source trace, not the sum over all lc places or all exceptional ruled surfaces.

## Remaining obstruction

Theorem A closes the Hodge sum in an elliptic-translation sector with a Gorenstein minimal model, and more generally with bounded terminal basket mass. Theorem B reduces the positive relative $(2,0)$ variation to a degree-three line and removes an arbitrary unitary summand from degree-three cohomology.

Outside that bounded sector, neither the terminal basket mass nor the conductor of the remaining nonunitary $(1,1)$ variation is bounded. The source divisor-supported term also remains uncontrolled. Theorem C rules out using isolated non-klt point count or fixed branch multiplicity as a substitute for these data, while (23) shows that much of the apparent local conductor must be canceled before any source estimate is attempted.

No global cubic counterfamily, uniform bound for all residual cubic maps, or universal production of bounded-degree maps is proved.
