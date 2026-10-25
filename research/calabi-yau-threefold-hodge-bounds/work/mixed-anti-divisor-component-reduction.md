# Mixed anti-divisor component reduction

Date: 2026-10-25. Status: new extension to arbitrary mixed support, pending separate mathematical review. Relative-canonical nefness supplies the missing genus-two boundary estimate. The fixed-curve normality and weighted component bound now hold without a restriction on the other component genera. Partial-normalization pencil descent excludes every genus-two component of carried degree two. Outside a further accepted bounded-volume branch, every proper component is uniruled, and every remaining genus-two component belongs to an exchanged pair of degree-three components.

## Result

Retain the actual atomic even-scroll cover $(U,L,\iota)$, and write

$$
D=(z=0)=\sum_i m_iD_i\in|L|,\qquad
L^3=2V,\qquad V\ge730,
\tag{1}
$$

$$
LC=a=4(r-1),\qquad
\delta=r-2\ge V/3-3,
\qquad L^2T\ge\delta\quad\text{for every prime }T\subset U.
\tag{2}
$$

Here $C\simeq\mathbf P^1$ is the entire involution-fixed locus. The last inequality is the [atomic prime-degree floor](bounded-chern-section-atomic-selector.md#the-actual-cover-is-atomic-outside-a-bounded-branch). For each component, use its minimal normalization resolution and one of its established low-degree fibrations:

$$
\rho_i:S_i\longrightarrow D_i^\nu\longrightarrow D_i,
\qquad p_i:S_i\longrightarrow B_i,
\qquad N_i=\rho_i^*(L|_{D_i}),
\tag{3}
$$

$$
W_i=N_i^2=L^2D_i,\qquad
e_i=N_iF_i\in\{1,2,3\},\qquad
N_i=m_iK_{S_i}+\Delta_i,\quad\Delta_i\ge0.
\tag{4}
$$

The component adjunction already gives $g(F_i)\le2$, and genus two requires $m_i=1$.

Then, without assuming that the whole divisor is reduced,

$$
\boxed{
D\text{ is regular at }\eta_C;
\text{ exactly one component }P\text{ contains }C,
\text{ and its multiplicity is one}.
}
\tag{5}
$$

For this component,

$$
\boxed{
B_P\simeq\mathbf P^1,\qquad e_P=2,\qquad
g(F_P)\in\{0,1\},\qquad L^2P\ge2\delta.
}
\tag{6}
$$

In particular,

$$
\boxed{\sum_i m_i\le5.}
\tag{7}
$$

Every other genus-two component has multiplicity one and fibre degree three. After also removing the accepted fibred branch and the branch with an integral nef-big polarization of volume at most forty-eight, every proper component has uniruled normalization. In that residual scope,

$$
\boxed{
g(F_i)=2\ \Longrightarrow\
B_i\simeq\mathbf P^1,\quad e_i=3,\quad
\iota(D_i)\ne D_i.
}
\tag{8}
$$

Thus any remaining genus-two components occur in exchanged pairs, with at most two pairs. Neither (5) nor (8) excludes additional components away from $C$.

## The genus-two canonical bound

Let $p:S\to B$ be a smooth projective surface fibred in smooth connected curves of genus at least two, and let $N$ be integral, nef and big, with $NF=e>0$. Then

$$
\boxed{K_SN\ge(2g(B)-2)e+1\ge-2e+1.}
\tag{9}
$$

To see this, contract the vertical $(-1)$-curves to a relatively minimal fibration $p_0:S_0\to B$. Its relative canonical class is nef by Arakelov's theorem. A primary proof is [Beauville's appendix, theorem (a) and its proof, printed pp. 343–344](https://numdam.org/item/10.24033/bsmf.1965.pdf#page=26). Although the displayed theorem uses a minimal surface, its proof uses minimality only for curves contained in a fibre, through adjunction and the exclusion of vertical $(-1)$-curves. The same proof therefore applies to relative minimality. Its horizontal argument uses semistable base change and an effective vertical correction, including the isotrivial case and rational base.

If $\mu:S\to S_0$, write

$$
K_{S/B}=\mu^*K_{S_0/B}+E,\qquad E\ge0.
$$

The nef divisor $A=\mu^*K_{S_0/B}$ is not numerically trivial, since $AF=2g(F)-2>0$. Nef-big Hodge index excludes $NA=0$: on $N^\perp$ the intersection form is negative definite, whereas $A^2\ge0$. Thus $NA\ge1$ by integrality. Intersecting the displayed equality with $N$ proves (9).

For a genus-two component in (4), $m_i=1$ and

$$
\Delta_iF_i=e_i-2,\qquad
N_i\Delta_i=W_i-K_{S_i}N_i\le W_i+2e_i-1.
\tag{10}
$$

This is the additional estimate absent from the earlier lower-genus calculation. It needs no normality, canonical-singularity or base-rationality assumption on $D_i$.

## A boundary budget for every mixed divisor

For genus zero, the [relative blowup calculation](lower-genus-fixed-curve-normality.md#a-canonical-intersection-bound-for-a-lower-genus-ruling) gives $K_{S_i}N_i\ge-W_i/e_i-2e_i$. For genus one it gives $K_{S_i}N_i\ge-2e_i$. Together with (9), these imply, for every component in (4),

$$
N_i\Delta_i\le\left(1+\frac{m_i}{e_i}\right)W_i+2m_ie_i.
\tag{11}
$$

The existing component count gives $\sum_i m_i\le6$ before the present improvement, and $\sum_i m_iW_i=2V$. Therefore

$$
\boxed{\sum_iN_i\Delta_i\le4V+36.}
\tag{12}
$$

Let $b_C$ be the sum of the boundary coefficients over $C$ in all the $\Delta_i$, counted with their residue degrees over $C$. Projection formula gives $ab_C\le\sum_iN_i\Delta_i$. Since $a\ge4V/3-8$ and $V\ge730$, one has $4a>4V+36$, so

$$
b_C\le3.
\tag{13}
$$

The transverse completed equation of $D$ at $\eta_C$ is odd in its two normal parameters. For geometric reduced branches with multiplicities $n_\beta$, delta invariants $\delta_\beta$ and pairwise intersection orders $I_{\beta\gamma}$, the actual boundary formula is

$$
b_C=2\sum_\beta n_\beta\delta_\beta
+\sum_{\beta<\gamma}(n_\beta+n_\gamma)I_{\beta\gamma}.
\tag{14}
$$

The [branch analysis](lower-genus-fixed-curve-normality.md#mixed-support-with-lower-genus-component) used only (13)–(14) and this odd equation. It now applies to arbitrary component genera: at most two geometric branches occur; an exchanged pair would give even total order; and an invariant singular branch has odd multiplicity at least three, already contributing at least six to (14). The only local patterns are consequently

$$
\begin{cases}
\text{one smooth branch of multiplicity }1,3\text{ or }5;\\
\text{two transverse smooth branches of multiplicities }1\text{ and }2.
\end{cases}
\tag{15}
$$

There is no residue-field monodromy in these patterns, because there is only one branch of each occurring multiplicity. Each relevant global component is invariant and regular at $\eta_C$, and its strict transform of $C$ is rational and horizontal. The base of its ruling is therefore $\mathbf P^1$.

Hodge index makes that ruling invariant: $W_i\ge\delta>18$ and

$$
2W_i(F_i\cdot\iota(F_i))\le4e_i^2
$$

give $F_i\cdot\iota(F_i)=0$. The fixed horizontal curve makes the base action trivial. Since $L$ is pulled back from the threefold quotient, its degree on a general fibre is even, hence is two.

## Remove the extra multiplicities

A component of multiplicity at least two has fibre genus zero or one by (4). For a component through $C$ in this lower-genus situation, the [quotient-polarization identity](anti-divisor-quotient-polarization-bound.md#the-quotient-identity) gives

$$
N_iK_{S_i}=-W_i-4+a.
$$

Intersecting (4) with $N_i$ yields

$$
W_i\ge\frac{m_i}{m_i+1}(a-4).
\tag{16}
$$

Thus a sole branch of multiplicity three or five would give

$$
2V\ge m_iW_i\ge\frac94(a-4)
\ge3V-27>2V,
\tag{17}
$$

which is impossible.

For the two-branch pattern, denote the component multiplicities by one and two. The multiplicity-two component is lower genus, so (16) gives $W_2\ge\tfrac23(a-4)=\tfrac83\delta$. The multiplicity-one component might be genus two; its atomic degree floor alone suffices. Namely,

$$
2V\ge W_1+2W_2
\ge\frac{19}{3}\delta
\ge\frac{19V}{9}-19>2V.
\tag{18}
$$

This removes the last extra pattern without applying the lower-genus quotient identity to a genus-two component. Equation (5) follows.

## Exclude degree-two genus-two components

The [mixed vertical-conductor theorem](mixed-vertical-conductor-pencil-descent.md) excludes every genus-two component with $e_i=2$. Its two steps retain the whole scheme structure. First, the vertical adjunction boundary lets the normalization pencil extend across the full nonnormal conductor and the possibly nonreduced complementary divisor, using $H^1(D,\mathcal O_D)=0$. Second, the resulting generated whole-divisor pencil has general $L$-degree two and contradicts the atomic prime-degree floor by the nef Bogomolov inequality. No movable destabilizer or irreducibility of the whole divisor is needed.

For completeness, the numerical contradiction behind the second step is especially short. With $v=L^3$, $t$ the pencil degree and $a_B=L^2B$ for an effective nonzero destabilizing divisor, one has

$$
\delta\le a_B<v/2,\qquad
t\ge a_B-LB^2\ge a_B-a_B^2/v>\delta/2.
\tag{19}
$$

Here $v>4t$ supplies instability. At $t=2$ and $\delta>8$ this is impossible. The integral whole-divisor case was already excluded by vertical conductor descent; the new theorem supplies the proper-component case with arbitrary complement.

The distinguished component $P$ in (5) has degree-two fibres, so its genus is now zero or one. Apply (16) with multiplicity one:

$$
L^2P\ge\frac{a-4}{2}=2\delta.
\tag{20}
$$

Every other prime has degree at least $\delta$. If $M=\sum_i m_i$, then $2V\ge(M+1)\delta$. Since $7\delta\ge7V/3-21>2V$, this proves (7). The earlier cap of five no longer requires all components to have lower-genus fibres.

## Proper components are uniruled outside a bounded branch

There is a useful independent consequence of atomicity. Let $P$ be any proper prime component of $D$. Then $D-P>0$ and

$$
h^0(U,P)=h^0(U,L-(D-P))=1.
\tag{21}
$$

Suppose its normalization were not uniruled. A prime divisor on a smooth Calabi–Yau threefold admits directed flops to a nef divisor or to a divisorially contractible surface. The latter alternative is uniruled. This is the initial prime-divisor statement in [Wilson, §2](https://arxiv.org/html/1706.01268v8#S2), before any persistence or general-moduli hypothesis is imposed. Thus the nonuniruled prime reaches an integral nef prime $P'$ on a smooth projective flop model. Sections are preserved.

If $P'$ is not big, the accepted semiampleness input produces a fibred smooth model. If it is big, nef-big vanishing, Riemann–Roch and Chern nonnegativity on nef classes give

$$
2(P')^3+c_2P'=12h^0(P')=12,
\qquad c_2P'\ge0.
\tag{22}
$$

Put $v_P=(P')^3$. Then $1\le v_P\le6$, and

$$
(2P')^3=8v_P\le48,\qquad h^0(2P')=v_P+2\ge3.
\tag{23}
$$

The doubled class therefore gives an explicit small-volume polarization with at least three sections, placing the cover in the accepted [bounded-volume saturation branch](movable-volume-saturation.md#result). Its Hodge bound transfers to the original source by the existing cover comparison. No Chern sign on arbitrary effective divisors and no preservation of the carried $L$ through this flop sequence are needed.

Consequently every proper component has uniruled normalization after those accepted branches are removed. The statement is about actual proper components and uses (21); it is not an assertion that every rigid divisor on an arbitrary Calabi–Yau is rational.

## The remaining genus-two components are exchanged

Let $P$ be a genus-two component remaining in the scope of the preceding paragraph. It is proper and uniruled, has multiplicity one, and has fibre degree three by (19).

Its fibration base is rational. Otherwise, on a ruled model of its normalization, every general rational ruling curve maps constantly to the positive-genus base $B_P$. The fibration would factor through the ruling base. A general fibre would then be a union of rational ruling curves; connectedness makes its geometric genus zero, contrary to genus two. Thus $B_P\simeq\mathbf P^1$.

Suppose $\iota(P)=P$. The lifted involution on $S_P$ preserves the low-degree ruling by the same Hodge-index argument used above and induces an automorphism of $\mathbf P^1$. It has a fixed base point, whether that automorphism is trivial or nontrivial. The scheme-theoretic fibre cycle $F_0$ there is invariant and has

$$
N_PF_0=3.
\tag{24}
$$

On the other hand, every invariant curve cycle on $S_P$ has even $N_P$-degree. Paired prime curves contribute twice the same degree. For an invariant prime curve on which the involution is nontrivial, its normalization maps with degree two to its curve quotient, and $N_P$ is pulled back from the threefold quotient; its degree is therefore even. Finally, a pointwise fixed curve maps into $P\cap C$, which is finite because $P$ is not the distinguished component through $C$. Its $N_P$-degree is zero. These statements retain all multiplicities in an invariant cycle.

This contradicts (24). Hence $\iota(P)\ne P$. The involution exchanges it with another genus-two, multiplicity-one, degree-three component. Equation (7) and the distinguished multiplicity-one component through $C$ allow at most two such pairs, proving (8).

## Remaining scope

Every mixed anti-divisor is now generically regular along the fixed curve, with a unique multiplicity-one lower-genus component there and at most five weighted components in total. Degree-two genus-two components are excluded even with nonreduced complement. After the bounded branches explicitly removed in this note, any degree-three genus-two components are uniruled and occur in exchanged pairs over rational bases.

For such a degree-three component, $\Delta_iF_i=1$: one horizontal boundary section remains, and the restricted degree-three canonical series has its base point along that section. This prevents direct use of the vertical-conductor theorem. The arguments do not exclude those exchanged pairs, lower-genus components away from $C$, or the surviving integral rational-conductor case. They provide no unrestricted Hodge bound on their own.

The independent [canonical moving-volume theorem](canonical-moving-volume-bound.md#the-two-additional-source-rows) subsequently bounds every source of the actual even-scroll cover by $V\le254016$. The component configurations left by the present local and adjunction arguments therefore no longer represent an unbounded-volume branch; their geometric classification remains a separate question.
