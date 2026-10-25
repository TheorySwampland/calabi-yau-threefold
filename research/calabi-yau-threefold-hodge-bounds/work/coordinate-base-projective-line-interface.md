# Coordinate-base linkage over a projective line

Date: 2026-10-25. Status: new exact interface, pending separate mathematical review. An actual rank-six coordinate base on the minimum ample model admits two explicit presentations on $\mathbf P^1$, each with $2H^3$ rows and entries of degree at most three. The two linked Plücker coordinates have zero composition, and finite Gorenstein duality identifies the two parity actions as adjoints. This uses the free double of the original selector, without assuming that the double is minimal. It does not bound the point-supported spinor charge.

## Actual source and coordinate pair

Let $X$ be a smooth strict projective Calabi–Yau threefold in a nonfibred smooth birational class, and let $H$ be its actual nef minimum positive integral movable-volume selector. Work in the established range $d=H^3\ge730$, and write

$$
f:X\longrightarrow Z,\qquad H=f^*A,\qquad
r=h^0(X,H)=\frac{2d+c_2(X)H}{12}.
\tag{1}
$$

The ample model $Z$ is Gorenstein canonical with $K_Z\simeq\mathcal O_Z$, and $A$ is ample Cartier. The [all-Chern section theorem](all-chern-canonical-section-normality.md) supplies free $|2A|$. No freeness of $|A|$ is assumed here.

Fix a genuine rank-six relation, in Plücker form

$$
p_{12}p_{34}-p_{13}p_{24}+p_{14}p_{23}=0,
\tag{2}
$$

among six independent sections of $A$. Set

$$
x=p_{12},\qquad y=p_{13},\qquad
z=p_{14},\qquad w=p_{23},\qquad
a=p_{24},\qquad b=p_{34}.
\tag{3}
$$

Minimum-selector atomicity forbids a common prime divisor of $x,y$: its pullback would support two independent sections of $H-D$. Since $Z$ is Cohen–Macaulay, $x,y$ form a regular sequence. Thus

$$
C=V_Z(x,y)
\tag{4}
$$

is a projective Gorenstein curve, possibly reducible or nonreduced, with

$$
\omega_C\simeq\mathcal O_C(2A),\qquad
\deg A|_C=d,\qquad p_a(C)=d+1.
\tag{5}
$$

This is the entire complete-intersection curve, including any coordinate-base curve components. It is not replaced by its reduction or by one moving Serre component.

## Finite flat map and exact splitting

Choose general $q_1,q_2\in H^0(Z,2A)$ whose restrictions have no common zero on $C$. They define

$$
\rho:C\longrightarrow\mathbf P^1,\qquad
\rho^*\mathcal O_{\mathbf P^1}(1)=\mathcal O_C(2A).
\tag{6}
$$

The morphism is finite: the restriction of $2A$ to every integral component is ample, so no component is contracted. It is flat because $C$ is Cohen–Macaulay and the target is a smooth curve. Its degree is $2d$.

Put

$$
\mathcal E=\rho_*\mathcal O_C,\qquad
\mathcal F=\rho_*\mathcal O_C(A).
\tag{7}
$$

Then the splitting types are exactly

$$
\boxed{
\mathcal E=
\mathcal O\oplus
\mathcal O(-1)^{d-1}\oplus
\mathcal O(-2)^{d-1}\oplus
\mathcal O(-3),
}
\tag{8}
$$

$$
\boxed{
\mathcal F=
\mathcal O^{r-2}\oplus
\mathcal O(-1)^{2d-2r+4}\oplus
\mathcal O(-2)^{r-2}.
}
\tag{9}
$$

Here and below all bundles without a specified base are on $\mathbf P^1$.

For a direct verification, rational-singularity descent, nef-big vanishing and Serre duality give

$$
H^1(Z,kA)=H^2(Z,kA)=0\qquad(k\in\mathbf Z).
\tag{10}
$$

The Koszul sequence of $x,y$ therefore identifies the entire graded section algebra of $C$ with $R/(x,y)$, where

$$
R=\bigoplus_{n\ge0}H^0(Z,nA).
\tag{11}
$$

In particular,

$$
h^0(C,\mathcal O_C)=1,\quad
h^0(C,A)=r-2,\quad
h^0(C,-A)=0,\quad
h^0(C,2A)=d+1,
\tag{12}
$$

and $h^0(C,nA)=(n-1)d$ for $n\ge3$. The negative-degree statement in (12) follows from (10) and the Koszul sequence; it is not inferred just from ampleness on the reduction of a nonreduced curve.

Birkhoff–Grothendieck, (12), and their successive twists determine (8) and (9). For example, $h^0(\mathcal E)=1$ gives exactly one nonnegative summand, namely $\mathcal O$. Next $h^0(\mathcal E(1))=d+1$ and $h^0(\mathcal E(2))=3d$ give the two multiplicities $d-1$. The remaining summand is $\mathcal O(-3)$ because $\operatorname{rk}\mathcal E=2d$ and $\deg\mathcal E=-3d$. The same calculation gives (9), using $\operatorname{rk}\mathcal F=2d$ and $\deg\mathcal F=-2d$.

Equivalently, $R$ is a finite free graded module of rank $4d$ over

$$
\mathbf C[x,y,q_1,q_2],\qquad
\deg x=\deg y=1,\quad\deg q_1=\deg q_2=2.
\tag{13}
$$

Its basis multiplicities in weights $0,\ldots,6$ are

$$
1,\quad r-2,\quad d-1,\quad
2d-2r+4,\quad d-1,\quad r-2,\quad1.
\tag{14}
$$

The even and odd weights are precisely (8) and (9). These are actual finite maps and modules attached to the original minimum selector.

## Four multiplication maps and the linkage identity

Every $s\in\{z,w,a,b\}$ acts by multiplication on $C$, giving maps

$$
U_s:\mathcal E\longrightarrow\mathcal F,\qquad
V_s:\mathcal F\longrightarrow\mathcal E(1).
\tag{15}
$$

In the splittings (8)–(9), every matrix entry has degree at most three. Multiplication commutes, so

$$
V_sU_t=V_tU_s,\qquad
U_s(1)V_t=U_t(1)V_s.
\tag{16}
$$

The specified atomic pair gives more than commutativity. On $C$, the Plücker equation (2) is

$$
zw=0.
\tag{17}
$$

Consequently

$$
\boxed{
V_wU_z=V_zU_w=0,\qquad
U_w(1)V_z=U_z(1)V_w=0.
}
\tag{18}
$$

Thus the two linked coordinates define zero-composition pairs on the actual finite flat cover. The other two coordinates retain the commutation relations (16). No assertion that the kernels in (18) equal the corresponding images is made.

There is also a duality constraint. Since $\omega_C=\rho^*\mathcal O(1)$, finite Gorenstein duality gives

$$
\omega_{C/\mathbf P^1}\simeq\rho^*\mathcal O(3),
\qquad
\boxed{\mathcal E^*\simeq\mathcal E(3),\quad
\mathcal F^*\simeq\mathcal F(2).}
\tag{19}
$$

With these perfect pairings, $V_s$ is the adjoint of $U_s$: dualizing $U_s$ and twisting by $-2$ gives exactly $V_s$. This follows from compatibility of the Gorenstein trace pairing with multiplication by the section $s$.

## Presentation of the entire coordinate base

Let $\mathcal Z\subset C$ be the scheme defined by $z,w,a,b$. It is the full six-coordinate base scheme on $Z$, including any curve component and all embedded point structure. Finite pushforward is exact, so

$$
\boxed{
\rho_*\mathcal O_{\mathcal Z}
=\operatorname{coker}
\left(
\mathcal F(-1)^{\oplus4}
\xrightarrow{(V_z,V_w,V_a,V_b)(-1)}
\mathcal E
\right),
}
\tag{20}
$$

$$
\boxed{
\rho_*\mathcal O_{\mathcal Z}(A)
=\operatorname{coker}
\left(
\mathcal E^{\oplus4}
\xrightarrow{(U_z,U_w,U_a,U_b)}
\mathcal F
\right).
}
\tag{21}
$$

Each presentation has $2d$ rows and $8d$ columns, with entries of degree at most three. Hence elementary minor-degree estimates still grow with $d$; bounded entry degree does not make this a bounded-size presentation.

The common zero scheme is therefore accessible by actual finite-module and Fitting calculations. Recovering the spinor point charge $N=c_3(E_X)+c_3(F_X)$ still requires the ambient reflexive-hull and local-duality comparison. It is not identified here with the length of either cokernel in (20)–(21), and possible Tor terms from restriction to $C$ are not discarded.

## Why the quartic-module bound does not close the point charge

The [low-Chern ring interface](low-chern-quartic-ring-interface.md) bounds primitive quartics and gives a finite module over

$$
B=\mathbf C[R_1,R_2,R_3].
\tag{22}
$$

The six-coordinate algebra is instead

$$
A_W=\mathbf C[x,y,z,w,a,b].
\tag{23}
$$

If the six coordinates have a nonempty projective base, $R$ is not finite over $A_W$. Otherwise $R/(x,y,z,w,a,b)$ would be finite-dimensional over $\mathbf C$, forcing its projective base to be empty. Thus the finite-module theorem over $B$ cannot be used as a finite-module or norm theorem over $A_W$.

There is an even sharper scope distinction in the free-$H$ sector of [the rank-six deficit budget](lower-chern-rank-six-deficit-budget.md). Its complete canonical system has no fixed scheme, so the quartic bound already gives $q_4=0$: the full ring is cubic generated. This does not make a six-section subsystem free. The complete base and the coordinate base are different schemes.

The present construction avoids that nonfinite algebra by retaining the actual curve $C$ and the free double in (6). It gives the precise split bundles, adjoint maps, and zero-composition relation (18), but its ranks remain proportional to $d$.

No estimate $N=O(1)$ or residual absorption $P_{\rm res}\ge 2d-c_2(X)H-O(1)$ is proved. Such an estimate would require additional geometry of the compatible maps (15)–(19), or an ambient comparison controlling their saturation and point-defect contribution. Bounded generator weights alone have not supplied it.

## Complete-base ratio benchmark

There is a stronger conditional comparison when the coordinate base introduces no new divisorial valuation. Write $V=d$, $c=c_2(X)H$, and assume $c\le2V$. Suppose a rank-five or rank-six relation has coordinate ideal $J$ with the same integral closure as the complete base ideal $I$ of $|H|$. Then

$$
\boxed{7c\le10V+312.}
\tag{24}
$$

Neither freeness of $H$ nor generic lci structure of its base is required for this proposition. Equality of integral closures is an additional selection hypothesis, not a consequence of the projective-line presentations above.

Indeed, on a smooth common principalization, the divided coordinates generate the free complete moving divisor $M$. Put

$$
m=M^3,\qquad \beta=V-m,\qquad
t=\frac12K_YM^2,\qquad D=\frac{2V-c}{4}.
\tag{25}
$$

The [resolved complete-base calculation](rank-six-complete-base-selection-obstruction.md#exact-euler-correction) is independent of its former high-Chern numerical specialization. Its two globally generated spinor bundles have zero third Segre number. An extra fifth section would give an actual rank-three or rank-four relation, excluded by the minimum-selector property. Thus both bundles have exactly four sections, and their exact Euler identity gives

$$
4r-m-2t=16-2\bigl(h^1(E)+h^1(G)\bigr)\le16.
\tag{26}
$$

The general complete-system section is Du Val. Restricting the resolved complete system to it identifies $t$ with the canonical moving-curve half-discrepancy. The [canonical discrepancy decomposition](canonical-half-discrepancy-section-budget.md#the-source-discrepancy-decomposition) gives $0\le t\le\beta$, while the birational canonical surface inequality gives $\beta\le D+10$. Consequently (26) implies

$$
c-V+3\beta-6t\le48,
\qquad c\le V+3\beta+48\le V+3D+78.
\tag{27}
$$

Substitution of $D$ proves (24). The old high-Chern estimate $t\le20+2D-2\beta$ is not used outside its established Castelnuovo range. In particular, any unbounded sequence with such complete-base relations has Chern ratio at most $10/7$. This does not produce a relation satisfying the integral-closure hypothesis or control the extra coordinate base when that hypothesis fails.
