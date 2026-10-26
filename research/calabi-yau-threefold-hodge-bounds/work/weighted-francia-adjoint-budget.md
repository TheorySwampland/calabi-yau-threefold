# Weighted Francia adjoint budget

Date: 2026-10-27. Status: new all-core count and a weighted extension for selected trivial-character integral elliptic blocks, pending separate mathematical review. Castelnuovo's inequality applies to the actual adjoint system and bounds every minimal core. A primitive parameter algebra can also be retained by a larger Gorenstein surface contraction: its full length contributes to both canonical volume and geometric genus. The resulting bound still depends on the unresolved Chern deficit. A determinant or monodromy argument alone does not remove that dependence.

## Result

Use the actual nonfibred minimum-selector source $(X,H)$, a general normal Du Val member $S\in|H|$, and its minimal resolution $\pi:\Sigma\to S$. Write

$$
K=K_\Sigma,\qquad
V=H^3=K^2\ge730,\qquad
r=h^0(X,H),\qquad
c=c_2(X)H,\qquad
\delta=V-3r=\frac{2V-c}{4}.
\tag{1}
$$

Here $q(\Sigma)=0$, $p_g(\Sigma)=r-1$, $K$ is nef and big, $|2K|$ is free, and the complete canonical map is birational. These are the established properties of the actual source; no arbitrary canonical surface is substituted for it.

Let $F_1,\ldots,F_s$ be all the minimal cores supplied by the [Francia block theorem](francia-block-adjoint-contraction.md#result). Then

$$
\boxed{2s\le V-3r+10=10+\delta.}
\tag{2}
$$

In particular, $c\ge2V$ implies $s\le5$. More generally, with $t=\max\{0,\delta\}$, one has $s\le\lfloor(10+t)/2\rfloor$. Equation (2), with its signed $\delta$, is the stronger statement.

There is a weighted extension with additional, explicit hypotheses. Choose some of these cores whose selected block has an integral genus-one positive curve and the end-chain configuration

$$
E_i-R_{i,1}-\cdots-R_{i,n_i},\qquad
E_i^2=-1,\quad KE_i=p_a(E_i)=1,\quad
R_{i,j}^2=-2,\quad KR_{i,j}=0.
\tag{3}
$$

Require the actual normal character to be trivial, and use the [primitive parameter theorem](trivial-character-quartic-algebra.md#result). If the positive fixed multiplicity is $m_i$, put

$$
N_i=n_i+1,\qquad
b_i=\min(m_i,e_{N_i})
=\dim\mathcal Q(\text{selected block }i).
\tag{4}
$$

That theorem supplies an actual global transverse parameter on the primitive symbolic curve $F_{i,b_i}\subset\operatorname{Bs}|H|$, with

$$
H^0(F_{i,b_i},\mathcal O_{F_{i,b_i}})
=A_i\simeq\mathbf C[t]/(t^{b_i}).
\tag{5}
$$

The integral curve $E_i$ may be smooth, nodal, or cuspidal; it is smooth at its chain attachment. In the smooth case, the [base Hilbert algebra theorem](trivial-character-base-hilbert-algebra.md#result) identifies $A_i$ with the actual completed local ring of $\operatorname{Hilb}(\operatorname{Bs}|H|)$ at $[E_i]$.

Give each chosen core weight $b_i$ and every remaining core weight one. If $I$ is the chosen index set, set

$$
w=(s-|I|)+\sum_{i\in I}b_i.
\tag{6}
$$

Then

$$
\boxed{2w\le10+\delta.}
\tag{7}
$$

Thus the full intrinsic contribution of each selected trivial-character integral elliptic block is charged, including its nilpotent parameter length. If the complete fixed scheme has the disjoint selected-block decomposition required by the [exact fixed-quotient theorem](canonical-quartic-fixed-quotient.md), and all its nonzero contributions are of this type, then $q_4=w$ and (7) bounds the actual total primitive quartic contribution. Without that decomposition, (7) bounds the stated weighted collection; it does not assert a direct sum across an attachment to another positive component.

The weighted cycles construct an actual birational projective contraction $g:\Sigma\to T$ with

$$
\boxed{
K_T^2=V+w,\qquad
p_g(T)=r-1+w,\qquad
q(T)=0,\qquad
\chi(\mathcal O_T)=r+w.
}
\tag{8}
$$

For each index in $I$, its nonrational direct-image module is the structure sheaf of an actual fat point isomorphic to $\operatorname{Spec}A_i$. In particular, it is not replaced by $b_i$ reduced skyscraper sheaves.

## A Castelnuovo estimate for the actual adjoint system

The following observation proves (2) and will also prove (7).

Suppose that $D\ge0$ is an actual effective divisor on $\Sigma$ such that

$$
L=K+D\text{ is nef and big},\qquad
L|_D\simeq\mathcal O_D,\qquad
h^0(\mathcal O_D)=KD=-D^2=w,
\tag{9}
$$

and the residue map $H^0(\Sigma,L)\to H^0(D,\mathcal O_D)$ is onto. Then $|L|$ is generated on the entire support of $D$. The residue sequence and $q(\Sigma)=0$ give

$$
p:=h^0(\Sigma,L)=r-1+w,\qquad L^2=V+w.
\tag{10}
$$

The system $|L|$ contains the complete canonical system multiplied by the defining section of $D$. Its rational map is therefore birational.

Resolve the actual fixed component and point base of $|L|$:

$$
\rho:\widetilde\Sigma\longrightarrow\Sigma,\qquad
\rho^*L=M+Z,\qquad
|M|\text{ free},\quad Z\ge0,\quad h^0(M)=p.
\tag{11}
$$

Because $|L|$ is generated along $D$, both the fixed support and all blowup centres can be chosen disjoint from $D$. Consequently

$$
M\cdot\rho^*D=0.
\tag{12}
$$

Write $K_{\widetilde\Sigma}=\rho^*K+E_\rho$, with $E_\rho\ge0$. The free divisor $M$ is nef, and

$$
\begin{aligned}
(K_{\widetilde\Sigma}-M)M
&=(\rho^*K+E_\rho-\rho^*L+Z)M\\
&=(-\rho^*D+E_\rho+Z)M\\
&=(E_\rho+Z)M\ge0.
\end{aligned}
\tag{13}
$$

A general member of $|M|$ is smooth and integral, and $|M|$ is birational. The nef-divisor form of Castelnuovo's inequality therefore gives

$$
M^2\ge3h^0(M)-7.
\tag{14}
$$

For precisely this form, see [Chen, *A Noether inequality in dimension 3*, Lemma 2.1, p. 4](https://arxiv.org/pdf/math/0110012v2#page=4). It applies on the smooth resolved surface in (11), with (13) providing its adjunction hypothesis. Equivalently, adjunction gives genus at least $M^2+1$ for the general curve, and its birational series in $\mathbf P^{p-2}$ gives (14) by the curve Castelnuovo bound.

Both $\rho^*L$ and $M$ are nef, so

$$
L^2-M^2=(\rho^*L+M)Z\ge0.
\tag{15}
$$

Combining (10), (14), and (15) gives

$$
V+w\ge3(r-1+w)-7,
\qquad
2w\le V-3r+10.
\tag{16}
$$

This argument retains every fixed component and infinitely near point base. It does not apply a smooth-surface geography theorem directly to a nonrational singular target.

For the unweighted case take $D=\sum_iF_i$. The [adjoint core theorem](francia-block-adjoint-contraction.md#the-actual-adjoint-residue-and-contraction) gives all of (9), the residue surjection, and $w=s$. This proves (2) for every minimal core, including nonreduced cores and cores with null components. When $s=0$, the same calculation uses $D=0$ and $L=K$.

## The primitive parameter curve has trivial dualizing sheaf

Fix one selected trivial-character integral elliptic block and omit its index. Put $N=n+1$, $b=b_i$, and $A=A_i$. The parameter from (5) gives

$$
F_b\subset S\subset X,\qquad
f:F_b\longrightarrow\operatorname{Spec}A,\qquad
A\simeq\mathbf C[t]/(t^b).
\tag{17}
$$

This is an actual proper flat Gorenstein family with sole geometric fibre the integral genus-one curve $E$. To check the assertion at an intrinsic node or cusp of $E$, use the smooth surface containing that Cartier curve. Locally $F_b$ has equation $u^b=0$, where $u$ is a local equation of $E$ and is a nonzerodivisor. The global parameter is $u$ times a unit, modulo $u^b$. The annihilator identities $\operatorname{Ann}(t^j)=(t^{b-j})$ give flatness over $A$, and the family is a relative hypersurface. At the chain endpoint the local algebra is $\mathbf C[[x,z]]/(z^b)$, with the same conclusion. In the smooth case this is also the actual universal Hilbert family.

Equation (5) gives $f_*\mathcal O_{F_b}=A$. The geometric fibre is reduced and connected, so the family is cohomologically flat in degree zero. Relative duality and cohomology and base change give a rank-one Hodge line. Its evaluation on the relative dualizing sheaf is an isomorphism on $E$, since $\omega_E\simeq\mathcal O_E$, and hence everywhere by Nakayama. That line is free over the local Artin ring $A$. Since $A$ is Gorenstein with trivial dualizing module, absolute duality gives

$$
\boxed{
\omega_{F_b}\simeq\mathcal O_{F_b},\qquad
H^0(F_b,\mathcal O_{F_b})=A,\qquad
\chi(\mathcal O_{F_b})=0.
}
\tag{18}
$$

For $b=1$ this is the ordinary integral genus-one statement. The actual parameter family in (17) supplies the full trivialization for $b>1$; triviality of a degree-zero restriction alone would not suffice.

## A truncated canonical cycle has the exact symbolic image

Define

$$
D_b=bE+\sum_{j=1}^{b-1}(b-j)R_j.
\tag{19}
$$

The sum is empty when $b=1$. It uses only the first $b-1$ roots, and $b\le N$ makes it an actual cycle on the given resolution. Direct intersection gives

$$
KD_b=b,\qquad D_b^2=-b,\qquad
(K+D_b)E=(K+D_b)R_j=0\quad(1\le j<b).
\tag{20}
$$

At the end singularity use the actual local model

$$
S=(xy=z^N),\qquad E=(y,z),\qquad I_{F_b/S}=(y,z^b).
\tag{21}
$$

On the chain oriented from $E$, the valuations of $y$ and $z$ along $R_j$ are $N-j$ and $1$. Thus both generators in (21) vanish along $D_b$: for $j<b$,

$$
\min\{N-j,b\}\ge b-j.
\tag{22}
$$

Conversely, vanishing to generic multiplicity at least $b$ along $E$ forces a regular function on the normal surface into its pure divisorial ideal $(y,z^b)$. The other root conditions in $D_b$ are already automatic by (22). Away from this singularity the statement is the ordinary Cartier multiple. Hence

$$
\pi_*\mathcal O_\Sigma(-D_b)=I_{F_b/S}.
\tag{23}
$$

Rationality of $\pi$ and its fibre dimension at most one give

$$
R^1\pi_*\mathcal O_{D_b}=0.
\tag{24}
$$

Indeed this follows immediately by pushing the divisor sequence and using $R^1\pi_*\mathcal O_\Sigma=0$ and $R^2\pi_*\mathcal O_\Sigma(-D_b)=0$. The same sequence yields

$$
0\longrightarrow\mathcal O_{F_b}
\longrightarrow\pi_*\mathcal O_{D_b}
\longrightarrow R^1\pi_*\mathcal O_\Sigma(-D_b)
\longrightarrow0.
\tag{25}
$$

The last sheaf has finite support. By (20), $\chi(\mathcal O_{D_b})=0$; by (18), $\chi(\mathcal O_{F_b})=0$. Equation (24) and Euler characteristics in (25) force that finite sheaf to vanish. Thus

$$
\boxed{
R\pi_*\mathcal O_{D_b}=\mathcal O_{F_b},\qquad
R\pi_*\mathcal O_\Sigma(-D_b)=I_{F_b/S}.
}
\tag{26}
$$

This is the actual closed-subscheme image, with no residual point correction.

Proper duality now identifies $R\pi_*\omega_{D_b}$ with $\omega_{F_b}$. Lift a trivializing section from (18). At the generic point of $E$ the map is an isomorphism, so the lifted section is nonzero on the integral reduced $E$. The line $\omega_{D_b}|_E$ has degree zero by (20); hence that section has no zero, including at an intrinsic node or cusp. Each subsequent $R_j$ is a projective line on which $\omega_{D_b}$ also has degree zero. Nonvanishing propagates over the transverse chain intersections. Nakayama then gives a generator on the whole nonreduced cycle:

$$
\boxed{\omega_{D_b}\simeq\mathcal O_{D_b},\qquad
H^0(D_b,\mathcal O_{D_b})=A.}
\tag{27}
$$

The full nilpotent algebra in (27) is preserved by (26).

## The weighted contraction and its fat point

For every chosen index use $D_{b_i}$; for every other core use its original $F_j$. Their supports are disjoint by the [maximal-block and null-separation theorem](francia-block-adjoint-contraction.md#separation-and-the-lattice-of-equality-cycles). Let $D$ be their sum.

Equations (20), (27), and the corresponding minimal-core identities give

$$
KD=w,\qquad D^2=-w,\qquad
\omega_D\simeq\mathcal O_D,\qquad
h^0(\mathcal O_D)=h^1(\mathcal O_D)=w.
\tag{28}
$$

The divisor $L=K+D$ has degree zero on every component of $D$. Every prime outside $D$ meets both the nef $K$ and the effective $D$ nonnegatively. Thus $L$ is nef and has square $V+w>0$.

The residue sequence

$$
0\longrightarrow\omega_\Sigma
\longrightarrow\omega_\Sigma(D)
\longrightarrow\omega_D
\longrightarrow0
\tag{29}
$$

and $q(\Sigma)=0$ give the required residue surjection. Hence (9) holds, and (16) proves the weighted inequality (7).

There is also an actual contraction. Since

$$
2L-D=K+L,
\tag{30}
$$

nef-big vanishing makes $H^0(2L)\to H^0(D,\mathcal O_D)$ onto. This generates $2L$ along $D$; away from $D$, the included system $|2K|+2D$ generates it. Thus $|2L|$ is free. Its Stein factorization gives a birational projective morphism $g:\Sigma\to T$ to a normal projective surface.

The contracted support consists of $D$ and the $K$-null curves disjoint from it. The latter give Du Val singularities. A residue section restricting to $1$ trivializes $L$ on a neighborhood of each component of the contracted support of $D$. Its nonvanishing neighborhood contains the full inverse image of a suitable neighborhood on $T$, by properness. Along the disjoint Du Val configurations, ordinary canonical descent applies. Thus $L$ descends to the actual invertible canonical sheaf of $T$:

$$
\boxed{g^*K_T=K+D.}
\tag{31}
$$

Normal surfaces are Cohen–Macaulay, so $T$ is Gorenstein.

For a chosen block, write $t=g(\operatorname{Supp}D_b)$. The restriction of $2L$ to $D_b$ is trivial and the restriction of sections is all of $A$. Choose one section restricting to $1$. Ratios with it, on its nonvanishing chart, restrict to every element of $A$. Consequently the scheme-theoretic image of $D_b$ in $T$ is a closed fat point

$$
\zeta_b\hookrightarrow T,\qquad
\zeta_b\simeq\operatorname{Spec}A.
\tag{32}
$$

This also identifies the map $\mathcal O_{T,t}\twoheadrightarrow A$ governing the module action.

By (27), $\mathcal O_{D_b}(-D_b)\simeq K|_{D_b}$. For every $a\ge1$, equations (26) and the positive-degree filtration on the primitive thickening give

$$
H^1(D_b,\mathcal O_{D_b}(-aD_b))
=H^1(F_b,aH)=0.
\tag{33}
$$

The successive divisor sequences therefore make $H^1((a+1)D_b,\mathcal O)$ map isomorphically to $H^1(aD_b,\mathcal O)$ for all $a\ge1$. These are isomorphisms of $\mathcal O_{T,t}$-modules. The $D_b$-adic filtration is cofinal with the fibre filtration, since their radicals agree. The [theorem on formal functions](https://stacks.math.columbia.edu/tag/02OC) identifies the completed direct-image module with $H^1(D_b,\mathcal O_{D_b})$.

Serre duality and (27) identify this last $A$-module with $\operatorname{Hom}_{\mathbf C}(A,\mathbf C)$. The curvilinear Artin algebra $A$ is Gorenstein, so this dual is a free rank-one $A$-module. Faithful completion gives

$$
\boxed{
(R^1g_*\mathcal O_\Sigma)_t\simeq\mathcal O_{\zeta_b},
\qquad
\operatorname{length}(R^1g_*\mathcal O_\Sigma)_t=b.
}
\tag{34}
$$

The isomorphism of rank-one modules need not be canonical. The algebra $\mathcal O_{\zeta_b}$ and its nilpotent action are actual objects. For the unweighted cores the same calculation is the already established length-one statement. Leray now gives $q(T)=0$ and increases $h^2(\mathcal O)$ by $w$; (31) gives the volume increase. This proves (8).

## The family retains the weight but its determinant does not count it

Fix the actual curves $F_{i,b_i}$ chosen above. Each is a subscheme of the complete ambient base. The remaining minimal images are intrinsic by the [core-family theorem](elliptic-core-family-ambient-obstruction.md#result). Let $G$ be their disjoint union. It is lci in $X$ and satisfies

$$
\omega_G\simeq\mathcal O_G,\qquad
\dim H^0(G,\omega_G)=w.
\tag{35}
$$

For the selected curves, the lci assertion follows locally from the ambient ideal $(y,z^{b_i})$ at the chain endpoint and from the Cartier-multiple description elsewhere. Smoothness of the reduced elliptic curve is not needed for that assertion.

On the universal Cartier surface $p:\mathcal S\to P=\mathbf P(H^0(X,H))$, put

$$
\mathcal A_G=
\mathcal Hom_{\mathcal S}
(I_{G\times P/\mathcal S},\omega_{\mathcal S/P}).
\tag{36}
$$

Relative duality gives the actual residue sequence with quotient $\omega_G\boxtimes\mathcal O_P$. The universal Euler-sequence calculation and $R^1p_*\omega_{\mathcal S/P}=0$ therefore give

$$
\boxed{
0\longrightarrow T_P\longrightarrow p_*\mathcal A_G
\longrightarrow H^0(G,\omega_G)\otimes\mathcal O_P
\longrightarrow0,
\qquad
p_*\mathcal A_G\simeq T_P\oplus\mathcal O_P^{\oplus w}.
}
\tag{37}
$$

The splitting again follows from $H^1(P,T_P)=0$. On a parameter open where the selected configurations persist, (26) and proper duality identify this sheaf with the actual weighted adjoint section bundle. The contractions spread there by the same relative Proj argument as in the core-family theorem. No simultaneous resolution over the entire discriminant is asserted. For singular integral $E_i$, this assertion fixes the actual $F_{i,b_i}$ already constructed; it does not assert a new Hilbert-scheme characterization.

In particular,

$$
\det(p_*\mathcal A_G)=\mathcal O_P(r).
\tag{38}
$$

The extra weight contributes constant residues of degree zero. Along any complete parameter curve mapping to $P$ with $\mathcal O_P(1)$-degree $e$, the degree in (38) is $re$, independent of $w$. A parameter cover preserves that constant quotient. Thus a numerical charge for $w$ does not follow from this determinant alone; (7) comes instead from the birational adjoint system on an actual surface.

For $b>1$, the valuation of $E$ in the discrepancy formula (31) is $-b<-1$. The weighted target is then not log canonical. Since it is normal and Gorenstein, it is also not Du Bois by the canonical-sheaf criterion of [Kovács–Schwede–Smith, Theorem 1.1 and the following corollary](https://sites.math.washington.edu/~kovacs/current/papers/Kovacs_Schwede_Smith__The_canonical_sheaf_of_Du_Bois_singularities.pdf#page=2). Consequently the nilpotent coherent correction in (34) cannot simply be treated as additional pure Hodge variation. The Castelnuovo proof above does not require either of those singularity properties.

## Scope

The all-core bound (2) is unconditional within the stated minimum-source setting. The weighted bound (7) is proved for the selected trivial-character integral elliptic blocks governed by the actual primitive parameter theorem, together with weight one for every other core. Smoothness is required only for the further identification with the actual local Hilbert algebra of the ambient base.

Neither bound is absolute when $\delta=(2V-c)/4$ can grow. The construction does not identify $T$ with a section of the actual first ambient image, does not absorb finite direct-image defects invisible to a general canonical member, and does not weight arbitrary rational-positive minimal cores or internal attachments to other positive fixed components. It supplies a global weighted constraint and an actual fat-point contraction while leaving the uniform source bound open.

