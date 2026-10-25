# Quartic obstruction on a canonical cover section

Date: 2026-10-25. Status: new geometric restriction on actual quartic generators, pending separate mathematical review. A primitive quartic in the even-cover section ring forces positive first cohomology of the full canonical fixed part on a general invariant surface section. It also forces a disconnecting fixed subcycle of canonical degree at most two. The positive-degree possibilities are precisely Francia cycles. The result retains the null-root alternative and does not assert unconditional cubic generation.

## Result

Use the actual even-scroll cover and the notation of [quadratic freeness](near-high-chern-quadratic-freeness.md):

$$
U=X^{\dagger},\qquad L=H^{\dagger},\qquad
L^3=2V,\quad V\ge730,\qquad
h^0(U,L)=r+1.
\tag{1}
$$

The complete system $|L|$ is birational, has no fixed divisor, and $|2L|$ is free. The involution preserves the Calabi–Yau volume form; the degree-one eigenspaces have dimensions $r$ and one. The remaining positive base-curve rows have $c_2(U)L\in\{4,8,12,16,20\}$.

Let $x\in H^0(U,L)^+$ be general, let $D=(x=0)$, and let

$$
\rho:S\longrightarrow D
$$

be its minimal resolution. Then $D$ is integral normal Du Val, and

$$
K_S=\rho^*(L|_D),\qquad K_S^2=2V,
\qquad q(S)=0,\quad p_g(S)=r.
\tag{2}
$$

In particular, $S$ is a smooth minimal surface of general type. Its complete canonical system is birational, and $|2K_S|$ is free. Write

$$
|K_S|=|M|+Z
\tag{3}
$$

for its moving system and full scheme-theoretic fixed divisor. Let

$$
R=\bigoplus_{n\ge0}H^0(U,nL),\qquad
Q_4(R)=R_4/(R_1R_3+R_2R_2).
\tag{4}
$$

If $Q_4(R)\ne0$, then

$$
\boxed{H^1(Z,\mathcal O_Z)\ne0.}
\tag{5}
$$

Moreover, for a general canonical member $C=M_0+Z$, there is a nonzero effective subcycle $A\le Z$ such that $B=C-A$ is nonzero,

$$
A\cdot B=2,
\tag{6}
$$

and its numerical data belong to the following list.

| $K_SA$ | $A^2$ | $p_a(A)$ | Type of cycle |
| --- | --- | --- | --- |
| $0$ | $-2$ | $0$ | Null-root cycle |
| $1$ | $-1$ | $1$ | Francia cycle of degree one |
| $2$ | $0$ | $2$ | Francia cycle of degree two |

These are actual fixed subcycles on the resolution of an actual invariant cover section. Every positive-degree component of $A$ maps to a curve in the complete base locus of $|L|$. Consequently a positive row gives a base cycle of total $L$-degree one or two downstairs. No equality between its downstairs arithmetic genus and $p_a(A)$ is needed.

The two conclusions (5) and (6) are simultaneous necessary conditions. They do not say that the subcycle in (6) must be positive-degree: a null-root disconnection can coexist with positive first cohomology elsewhere in $Z$.

## The invariant surface and its canonical ring

The source general section is normal Du Val by the [source normal-section theorem](near-high-chern-quadratic-freeness.md#normality-on-the-smooth-source). Its intermediate image $D_Z$ on the contraction space $Z_{\mathrm{source}}$ is also normal Du Val: the restricted contraction has structure-sheaf pushforward $\mathcal O_{D_Z}$ and is crepant. This intermediate transfer is recorded explicitly in [the source base-curve calculation](source-base-curve-cover-ramification.md#an-ade-contact-inequality).

The invariant divisor $D$ is the finite double pullback of $D_Z$. The branch curve meets a general $D_Z$ in finitely many points, and the cover is étale away from the branch locus. Thus $D$ is smooth in codimension one. It is a Cartier divisor in smooth $U$, so it is Cohen–Macaulay; Serre's criterion makes it normal. Nef-big vanishing and the divisor sequence give $H^0(D,\mathcal O_D)=\mathbf C$, hence it is connected and therefore integral. The finite map $D\to D_Z$ is quasi-étale. Canonical singularities ascend here: the discrepancy formula for a finite quasi-étale map preserves klt singularities, and the Cartier adjunction formula makes $D$ Gorenstein. A Gorenstein klt surface is Du Val.

Adjunction and crepancy give the first two identities in (2). The divisor sequence and nef-big vanishing give $q(D)=0$ and $h^0(D,K_D)=r$; rationality of Du Val singularities transfers these to $S$. Restriction of the ambient complete section space is surjective, so its birational map restricts to the complete canonical map on a general $D$. Pullback of the free doubled system gives the freeness of $|2K_S|$.

For every $n\ge0$, the exact sequence

$$
0\longrightarrow\mathcal O_U((n-1)L)
\xrightarrow{x}\mathcal O_U(nL)
\longrightarrow\mathcal O_D(nK_D)\longrightarrow0
\tag{7}
$$

is surjective on global sections. For $n\ge2$ this follows from nef-big vanishing; for $n=1$ it uses $H^1(U,\mathcal O_U)=0$, and for $n=0$ it uses Serre duality and $H^2(U,L)=0$. Hence

$$
\boxed{R/(x)\simeq R(S,K_S).}
\tag{8}
$$

Since $xR_3\subset R_1R_3$, passage through this quotient preserves the degree-four indecomposable space:

$$
Q_4(R)\simeq
\frac{H^0(S,4K_S)}
{H^0(S,K_S)H^0(S,3K_S)+H^0(S,2K_S)^2}.
\tag{9}
$$

The minimal resolution is equivariant, and $x$ is invariant. With the adjunction linearization, (8) and (9) respect both involution eigenspaces. Thus a primitive quartic of either character is subject to the same geometric obstruction below.

## Generalized Noether on a canonical member

A curve on a smooth surface is numerically three-connected when every decomposition into nonzero effective subcycles has intersection at least three. Franciosi–Tenni prove that its canonical ring is generated in degree one if its arithmetic genus is at least three, it is three-connected, and it admits no finite degree-two map to $\mathbf P^1$. Their theorem allows nonreduced divisors on a smooth surface; there is no reducedness or planarity hypothesis to add in this setting. See [Theorem 3.3 and Definition 2.2](https://pagine.dm.unipi.it/franciosi/lavori/franciosi-tenni2.pdf#page=9).

Choose a general $C\in|K_S|$; adjunction gives $p_a(C)=2V+1$. Its moving component is integral and generically reduced by Bertini, because the canonical map has surface image. Moreover, $C$ is not honestly hyperelliptic. To see this without assuming that $C$ is integral, use

$$
H^0(S,2K_S)\twoheadrightarrow H^0(C,\omega_C),
\qquad \omega_C\simeq\mathcal O_C(2K_S),
\tag{10}
$$

where surjectivity follows from $H^1(S,K_S)=0$. The free doubled canonical map is birational, because it contains the squares of the birational canonical system. A general moving member meets the open set over which that morphism is an isomorphism onto its image. Therefore the canonical morphism of $C$, identified by (10) with this restricted morphism, has a fibre of scheme length one over a general point of its moving image. In contrast, for a finite degree-two map from a connected Gorenstein curve to $\mathbf P^1$, the canonical system factors through that map and its fibres have generic length two. This excludes honest hyperellipticity, including the reducible or nonreduced double-cover alternatives.

If $C$ were three-connected, generalized Noether would give a surjection

$$
\operatorname{Sym}^2H^0(C,\omega_C)
\twoheadrightarrow H^0(C,\omega_C^2).
\tag{11}
$$

Lift its factors by (10). The sequence for $4K_S$ restricted to $C$ has kernel $c\,H^0(S,3K_S)$, where $c$ defines $C$. Consequently

$$
H^0(S,4K_S)
=H^0(S,2K_S)^2+c\,H^0(S,3K_S),
\tag{12}
$$

which makes (9) zero. Thus a primitive quartic forces failure of three-connectedness for a general canonical member. This is a multiplication statement about the actual section ring, not only its Hilbert function.

## The disconnecting cycle is fixed and small

Put $W=K_S^2=2V$. Every canonical member is numerically two-connected. Indeed, suppose $C=A+B$ with nonzero effective divisors and put $t=AB$ and $a=K_SA$. After interchanging $A,B$, assume $0\le a\le W/2$. If $t\le0$, then

$$
A^2=a-t\ge a\ge0,
\qquad A^2\le\frac{a^2}{W}.
$$

For $a>0$ this contradicts $a\le W/2$; for $a=0$ it contradicts negative definiteness on $K_S^{\perp}$. Thus $t>0$. Adjunction gives

$$
2p_a(A)-2=A^2+K_SA=2A^2+t,
\tag{13}
$$

so $t$ is even. Therefore $t\ge2$.

Failure of three-connectedness consequently gives $t=2$. Hodge index then says

$$
a-\frac{a^2}{W}\le2.
\tag{14}
$$

On $[0,W/2]$ the left side increases. If the integer $a$ were at least three, it would be at least $3-9/W>2$, since $W>9$. Thus $a\in\{0,1,2\}$. Now $A^2=a-2$ and (13) give exactly the three rows in the result.

Finally, this small side cannot contain the general moving member $M_0$. The moving divisor $M$ is nef, and the resolved canonical map is birational onto a nondegenerate surface in $\mathbf P^{r-1}$. Its degree is at least $r-2$, so

$$
K_SM\ge M^2\ge\deg\operatorname{im}\phi_{K_S}
\ge r-2>2.
\tag{15}
$$

Here resolving the isolated base points only decreases the moving self-intersection. Since $M_0$ is integral and has multiplicity one in a general canonical member, the bound $K_SA\le2$ implies $A\le Z$. This proves (6) and the table.

## The cohomology obstruction and a stronger conditional criterion

[Konno, Theorem B(1), printed p. 228](https://www.numdam.org/item/RSMUP_2008__120__227_0.pdf#page=2), proves cubic generation of the canonical ring when the surface is regular, $p_g\ge2$, $K^2\ge3$, the moving canonical system has an irreducible member, and $H^1(Z,\mathcal O_Z)=0$. All hypotheses except the last have been verified above. Equations (8) and (9) therefore prove (5). In particular, fixed cycles supported entirely on the exceptional sets of rational double points cannot be the only obstruction: every effective cycle on such a set has vanishing first structure-sheaf cohomology.

For use with an actual description of the base scheme, Konno's Theorem B(2) gives another sufficient criterion for cubic generation. It requires that $Z$ contain no Francia cycle and admit a decomposition

$$
Z=\Delta+\Gamma_1+\cdots+\Gamma_s,
\tag{16}
$$

where $K_S\Delta=0$, the support of $\Delta$ is disjoint from the rest, every $\Gamma_i$ is chain-connected with $K_S\Gamma_i>0$, the line bundle $\mathcal O_{\Gamma_i}(-\Gamma_i)$ is nef, and $\mathcal O_{\Gamma_i}(\Gamma_j)$ is numerically trivial for $i\ne j$. Chain-connected means that for every proper nonzero subcycle $B<\Gamma_i$, some irreducible component $E$ of $B$ has $(\Gamma_i-B)E>0$. These are additional geometric hypotheses; neither the cover's small Chern pairing nor the known Hilbert function establishes them.

The [quartic-generation theorem](free-double-quartic-generation.md) already eliminates all generator degrees above four. Thus either verified sufficient criterion here makes the actual full cover ring cubic-generated. What remains in the unresolved case is an actual fixed-part cohomology and low-disconnection problem, with the null-root-plus-positive-cohomology possibility explicitly retained. No finite-base theorem, negative cone deformation, or absolute Hodge bound follows merely from this reduction.

The subsequent [uniform quartic-generator bound](even-cover-quartic-generator-bound.md) controls the remaining obstruction quantitatively: the full fixed scheme has $h^1(\mathcal O_Z)\le10$, the actual cover has at most thirty primitive quartics, and its invariant quartic subspace has dimension at most fifteen. These bounds use the moving-volume defect and multiplication on the integral moving curve; they do not assume that the null-root alternative above disappears.
