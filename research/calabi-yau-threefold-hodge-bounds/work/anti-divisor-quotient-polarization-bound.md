# Quotient polarization of the anti-divisor

Date: 2026-10-25. Status: new quotient-surface intersection identity and geometric exclusion, pending separate mathematical review. An integral actual anti-divisor can have only a rational degree-two normalization ruling over the projective line. The genus-one alternative is excluded by comparing its canonical intersection with the degree-one polarization on the involution quotient. The same identity removes the remaining generic multiplicity patterns along the fixed curve when all anti-divisor components have lower-genus rulings.

## Result

Retain the actual even-scroll cover $(U,L,\iota)$ and write

$$
D=(z=0)\in|L|,\qquad
L^3=2V,\qquad V\ge730,\qquad
LC=a=4(r-1),
$$

$$
r=\frac V3+\frac{m}{12}-1,
\qquad m=c_2(U)L\in\{4,8,\ldots,36\}.
\tag{1}
$$

Here $C\simeq\mathbf P^1$ is the entire fixed locus, and $L$ is pulled back from a Cartier line bundle on the threefold quotient.

If the whole anti-divisor $D$ is integral, then outside the accepted fibred-cover branch its minimal normalization resolution has an actual fibration

$$
\boxed{p:S\longrightarrow\mathbf P^1,
\qquad F\simeq\mathbf P^1,
\qquad NF=2,\qquad N=\rho^*(L|_D).}
\tag{2}
$$

Thus $S$ is rational. The divisor $D$ is regular at the generic point of $C$ but nonnormal elsewhere in the residual atomic case. Its adjunction boundary satisfies

$$
\boxed{
N K_S=a-2V-4,\qquad
N\Theta=4V+4-a,\qquad \Theta F=4,
\quad N\sim K_S+\Theta.}
\tag{3}
$$

The normalization section defect $q=h^0(S,N)-r$ and the conductor-cycle degree $\delta_L=L[\nu_*\mathcal O_{D^\nu}/\mathcal O_D]_1$ satisfy

$$
\boxed{
q=V+8-\frac m4+h^1(S,N)\ge V-1,
\qquad \delta_L=2V+4-2r.
}
\tag{4}
$$

There is also a mixed-support consequence. If every prime component of $D$ has a rational or elliptic normalization ruling, then

$$
\boxed{D\text{ is regular at the generic point of }C;
\text{ exactly one prime component contains }C,
\text{ with multiplicity one}.}
\tag{5}
$$

This statement does not make the whole divisor integral. Components away from $C$, and mixtures containing a genus-two component, are not excluded.

## The quotient identity

We first prove the surface statement used in both applications. Let $S$ be a smooth projective surface with a nontrivial involution and a connected-fibre fibration

$$
p:S\longrightarrow\mathbf P^1
\tag{6}
$$

preserved fibrewise by the involution. Suppose its general fibre has genus zero or one and has fixed points, so its involution quotient is rational. Let $N$ be an integral nef-big line bundle pulled back from an invariant morphism to a variety with a Cartier line bundle. Assume

$$
NF=2.
$$

Suppose exactly one fixed curve has positive $N$-degree, and the sum of the $N$-degrees of all fixed curves is $a$. Put $W=N^2$. Then

$$
\boxed{N K_S=-W-4+a.}
\tag{7}
$$

Blow up all isolated fixed points. In a local chart where the involution is $(x,y)\mapsto(-x,-y)$, the blowup makes the exceptional curve fixed pointwise and introduces no new isolated fixed point. Write $\widetilde S\to S$ for the resulting surface and $\widetilde N$ for the pulled-back polarization. Every new exceptional curve has $\widetilde N$-degree zero, and

$$
\widetilde N^2=W,\qquad
\widetilde N K_{\widetilde S}=N K_S.
\tag{8}
$$

The quotient

$$
q:\widetilde S\longrightarrow Q
$$

is now a finite flat double cover of a smooth surface. Its ramification divisor $R_q$ is the union of the fixed curves, each with coefficient one. The invariant morphism descends through the quotient, so there is an actual Cartier line bundle $M$ on $Q$ with

$$
\widetilde N=q^*M,\qquad M^2=W/2,
\qquad M\overline F=1,
\tag{9}
$$

where $\overline F$ is the general rational fibre of $Q\to\mathbf P^1$. The divisor $M$ is nef and big, by the finite pullback criterion. No descent based only on numerical invariance is used.

Contract vertical $(-1)$-curves on $Q$ to a relatively minimal ruled surface. At each contraction $\beta:Q_i\to Q_{i-1}$, write

$$
M_i=\beta^*M_{i-1}-b_iE_i.
$$

The pushed-down divisor stays integral and nef. Since $E_i$ is a fibre component and $M_i\overline F=1$, nefness forces $b_i=M_iE_i\in\{0,1\}$. The blowup identities therefore give

$$
M_i^2+M_iK_{Q_i}
=M_{i-1}^2+M_{i-1}K_{Q_{i-1}}+b_i-b_i^2
=M_{i-1}^2+M_{i-1}K_{Q_{i-1}}.
\tag{10}
$$

On the ruled endpoint $\mathbf F_n$, a divisor of fibre degree one has class $s+bf$, and direct intersection yields

$$
M^2+MK_Q=-2.
\tag{11}
$$

Equations (10)–(11) hold back on the actual quotient, regardless of the number of vertical blowups or infinitely near centres.

The double-cover canonical formula and the fixed-curve degree assumption now give

$$
K_{\widetilde S}=q^*K_Q+R_q,
\qquad \widetilde N R_q=a.
$$

Consequently

$$
N K_S=2MK_Q+a=-2M^2-4+a=-W-4+a,
$$

proving (7).

## Apply the identity to an integral anti-divisor

By [fibre parity](anti-divisor-fibre-parity.md), the normalization ruling has degree two. Its genus is at most two. The genus-two case is already in the accepted fibred-cover branch by [vertical conductor descent](vertical-conductor-pencil-descent.md), so assume genus zero or one.

The [lower-genus conductor budget](lower-genus-fixed-curve-normality.md#the-conductor-over-the-fixed-curve-is-too-expensive) makes $D$ regular at $\eta_C$. Its unique strict transform $C_S$ is rational, horizontal and pointwise fixed. Hence the ruling base is $\mathbf P^1$, and the involution acts trivially on it. Its general quotient fibre is rational; for an elliptic fibre this follows from the fixed points supplied by $C_S$.

There is exactly one fixed curve of positive $N$-degree, namely $C_S$, and $NC_S=a$. Indeed, a nonexceptional fixed curve must map into the ambient fixed curve $C$. Generic regularity of $D$ along $C$ supplies its unique normalization branch. Every other fixed curve is mapped to a point of $C$, so has $N$-degree zero.

All hypotheses of (7) hold, with $W=2V$. This gives

$$
N K_S=-2V-4+a.
\tag{12}
$$

Suppose the general fibre were elliptic. The canonical-intersection bound proved in [the lower-genus note](lower-genus-fixed-curve-normality.md#a-canonical-intersection-bound-for-a-lower-genus-ruling) gives $N K_S\ge-2NF=-4$. Equation (12) would force

$$
a\ge2V.
\tag{13}
$$

But (1) gives

$$
a=\frac{4V}{3}+\frac m3-8
\le\frac{4V}{3}+4<2V
\qquad(V\ge730).
\tag{14}
$$

This contradiction excludes genus one. Hence the fibres are rational, proving (2). The adjunction identities give (3). The independent normal-anti-divisor exclusion makes $D$ nonnormal somewhere, though the conductor cannot contain $C$.

## The exact normalization defect

The rational surface $S$ has $\chi(\mathcal O_S)=1$. Since $K_S-N\sim-\Theta$ and $\Theta F=4$, Serre duality gives $h^2(S,N)=0$. Riemann–Roch and (12) give

$$
h^0(S,N)-h^1(S,N)
=\frac{N^2-NK_S}{2}+1
=2V+3-\frac a2.
$$

Subtracting $r$, and using $a=4(r-1)$ and (1), proves

$$
q=2V+5-3r+h^1(S,N)
=V+8-\frac m4+h^1(S,N)\ge V-1.
$$

No vanishing of $H^1(S,N)$ is assumed. This improves the earlier atomic bound $\lceil(r-6)/2\rceil$ in this now-rational normalization case. As in [the normalization-quotient calculation](lower-genus-fixed-curve-normality.md#sharper-normalization-defect), $q=h^0(D,\mathcal Q\otimes L|_D)$ for the actual quotient $\mathcal Q=\nu_*\mathcal O_{D^\nu}/\mathcal O_D$.

There is also an exact cycle calculation. At each generic nonnormal curve of the integral Cartier surface $D$, its transverse local ring is a Gorenstein plane-curve ring. Gorenstein conductor duality says that the sum of the conductor orders on the normalization branches, counted with residue degrees, is twice the length of the normalization quotient. Intersecting this cycle equality with $L$ gives

$$
2\delta_L=N\Theta.
$$

The exceptional contribution to $\Theta$ has $N$-degree zero, so it adds no term. Substituting (3) gives $\delta_L=2V+2-a/2=2V+4-2r$, proving the second part of (4). The defect therefore grows linearly with $V$; the short normalization-pencil criterion does not by itself close this rational residual.

## Eliminate mixed multiplicity along the fixed curve

Assume every component of $D=\sum_i m_iD_i$ has a lower-genus ruling. The [mixed conductor budget](lower-genus-fixed-curve-normality.md#mixed-support-with-lower-genus-component) proves that the transverse equation at $\eta_C$ has only one of the following forms:

* One smooth geometric branch of multiplicity one, three or five.
* Two transverse smooth geometric branches, with multiplicities one and two.

Each branch belongs to a distinct invariant prime component regular at $\eta_C$, has trivial residue extension over $C$, and has rational ruling base and carried fibre degree two. For such a component, put

$$
W_i=N_i^2=L^2D_i,
\qquad
N_i\sim m_iK_{S_i}+\Delta_i,
\qquad \Delta_i\ge0.
\tag{15}
$$

The strict transform of $C$ is again the only fixed curve with positive $N_i$-degree. Formula (7) applies independently to this component:

$$
N_iK_{S_i}=-W_i-4+a.
$$

Intersecting (15) with the nef $N_i$ gives the necessary inequality

$$
\boxed{(m_i+1)W_i+4m_i\ge m_i a,
\qquad m_iW_i\ge\frac{m_i^2}{m_i+1}(a-4).}
\tag{16}
$$

The total weighted square is

$$
\sum_i m_iW_i=L^3=2V.
\tag{17}
$$

If the unique branch has multiplicity three or five, monotonicity of $m^2/(m+1)$ for positive integers and (16) give

$$
2V\ge\frac94(a-4)
\ge\frac94\left(\frac{4V}{3}-12\right)
=3V-27>2V.
\tag{18}
$$

Here we used the harmless weaker lower bound $a\ge4V/3-8$ from (1). If there are two branches of multiplicities one and two, (16)–(17) instead give

$$
2V\ge\left(\frac12+\frac43\right)(a-4)
\ge\frac{22V}{9}-22>2V.
\tag{19}
$$

Both contradictions hold throughout $V\ge730$. Therefore the only remaining local pattern is one smooth branch with multiplicity one. This proves (5), even when other global prime components occur away from $C$.

## A necessary degeneration count in the integral rational case

The surviving rational ruling also has a useful numerical restriction. Contract vertical $(-1)$-curves on $S$ to a relatively minimal ruled surface, pushing $N$ down at every step. If $b_i$ is its degree on the contracted curve, nefness and $NF=2$ give $b_i\in\{0,1,2\}$. The calculation in the lower-genus note gives the exact identity

$$
N K_S+\frac{N^2}{2}
=-4+\sum_i\left(b_i-\frac{b_i^2}{2}\right)
=-4+\frac{n_1}{2},
$$

where $n_1$ counts the steps with $b_i=1$. Comparing with (12),

$$
\boxed{n_1=2(a-V)=\frac{2V}{3}+\frac{2m}{3}-16.}
\tag{20}
$$

Thus any remaining integral rational anti-divisor needs linearly many degree-one vertical blowup steps. This is a count in a relative contraction factorization, not a count of distinct singular fibres or of distinct ambient base curves. Several steps can occur over one fibre, including infinitely near centres. No upper bound for this count is inferred from the current small Chern cap.

The original Hodge-bound problem is not closed by this result. A rational normalization ruling with horizontal conductor of total fibre degree four still need not descend to the singular anti-divisor, and mixed support containing a genus-two component remains outside (5).

The subsequent [scroll-normalization theorem](anti-divisor-quotient-scroll-normalization.md) identifies the actual quotient normalization with a normal rational scroll. Its invariant sections make the complete normalization polarization free and give $H^1(S,N)=0$, so (4) sharpens to the exact defect $q=V+8-m/4$. The theorem also determines the full ruling section algebra, whose relative model is a finite flat double cover of a Hirzebruch surface with only Du Val singularities, and the pure quotient-normalization module. It does not make the original threefold system free or descend the ruling through the conductor.
