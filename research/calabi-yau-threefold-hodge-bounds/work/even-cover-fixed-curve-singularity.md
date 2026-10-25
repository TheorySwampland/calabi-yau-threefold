# Fixed-curve singularity of the even-cover anti-divisor

Date: 2026-10-25. Status: new geometric exclusion, pending separate mathematical review. The actual anti-invariant divisor cannot be smooth, without assuming that the carried polarization is free. More generally, if it is normal with canonical singularities, it must have an even-index $A$ singularity on the fixed curve. Its genus-two fibration then has a fibrewise bielliptic involution, not a hyperelliptic one. This leaves the singular canonical case and the nonnormal or nonreduced case open.

## Result

Retain the actual construction of [the even-scroll cover](even-scroll-cover-reduction.md), its [birational-polarization theorem](even-cover-birational-polarization.md), and the [anti-divisor surface fibration](even-cover-anti-divisor-surface-fibration.md). Write $U=X^{\dagger}$, $L=H^{\dagger}$, and let

$$
D=(z=0)\in|L|,\qquad
H^0(U,L)=H^0(U,L)^+\oplus\mathbb Cz,
\qquad \dim H^0(U,L)^+=r.
\tag{1}
$$

The involution $\iota$ fixes exactly one smooth rational curve $C\subset U$. The established numerical identities are

$$
L^3=2V,\quad V\ge730,\qquad
LC=a=4(r-1),\qquad
r=\frac V3+\frac{c^{\dagger}}{12}-1\le\frac V3+2.
\tag{2}
$$

Then

$$
\boxed{D\text{ is not smooth}.}
\tag{3}
$$

More precisely, if $D$ is normal with canonical surface singularities, then

$$
\boxed{\operatorname{Sing}(D)\cap C\ne\varnothing,}
\tag{4}
$$

and every singular point of $D$ on $C$ has type $A_{2k}$ for some $k\ge1$. On the minimal resolution $S\to D$, the existing low-degree fibration is a genus-two fibration over $\mathbf P^1$, preserved fibrewise by the lifted involution. Its general fibre has elliptic quotient by that involution. At least one fixed exceptional curve above $C$ is vertical for this fibration.

No freeness, very ampleness or minimum property of $L$ is used. The assertion already holds for $V\ge730$; it does not require the later nonnegativity of the Chern functional on the carried pseudoeffective cone for $V>8751$.

## Canonical surface and its involution

Suppose that $D$ is normal with canonical singularities, and let $\rho:S\to D$ be its minimal resolution. The divisor exact sequence, strictness of $U$, and nef-big vanishing give

$$
h^0(\mathcal O_D)=1,\qquad h^1(\mathcal O_D)=0,
\qquad h^0(\omega_D)=r.
$$

Thus $D$ is connected and irreducible. Its canonical singularities are Du Val, so the resolution is crepant and its singularities are rational. Consequently

$$
K_S=\rho^*(L|_D),\qquad
K_S^2=2V,\qquad q(S)=0,\qquad p_g(S)=r,
\qquad \chi(\mathcal O_S)=r+1.
\tag{5}
$$

In particular $K_S$ is nef and big, but it is not assumed free.

The involution lifts to the minimal resolution. It acts by $-1$ on all of $H^0(S,K_S)$. To track the character, choose the invariant nowhere-vanishing three-form on $U$. Adjunction identifies a canonical section on $D$ with the residue of $s/z$ times this form, where $s$ is a section of $L$ modulo $\mathbb Cz$. Every such remaining section is invariant, whereas $z$ is anti-invariant. Rationality and crepancy transfer this character to $S$.

The strict transform $C_S$ of $C$ is a fixed smooth rational curve, and

$$
K_SC_S=a,
\qquad C_S^2=-a-2.
\tag{6}
$$

Every other fixed curve on $S$ is exceptional over $D$, hence a rational $(-2)$-curve with canonical degree zero. There might a priori also be isolated fixed points. The holomorphic Lefschetz formula excludes them. If their number is $n$, the surface involution formula gives

$$
1-r
=\frac{n-K_S\operatorname{Fix}_{\mathrm{div}}(\iota)}4
=\frac{n-a}{4}.
\tag{7}
$$

Since $a=4(r-1)$, one obtains $n=0$. The formula is [Atiyah–Singer, *The index of elliptic operators III*, Proposition 4.8](https://math.uchicago.edu/~shmuel/tom-readings/AS%20III.pdf#page=22): an isolated fixed point contributes $1/4$, while a fixed curve $E$ contributes $(1-g(E))/2+E^2/4=-K_SE/4$.

It follows that

$$
\pi:S\longrightarrow\Delta=S/\langle\iota\rangle
\tag{8}
$$

is a finite flat double cover of a smooth projective surface. Its branch divisor $B$ is a disjoint union of smooth curves, and $B\sim2N$ for a line bundle $N$ on $\Delta$. Taking invariants gives

$$
p_g(\Delta)=q(\Delta)=0,\qquad \chi(\mathcal O_\Delta)=1.
\tag{9}
$$

This is the geometric counterpart of the canonical-module calculation for the [conductor quotient](even-cover-conductor-algebra.md). The surface $\Delta$ here is obtained from the actual canonical resolution; no equality with a possibly singular first image is needed.

## The fibration is preserved fibrewise

Apply the existing low-degree curve construction to $D$ and its minimal resolution. It gives a moving integral curve class $F$ with

$$
1\le K_SF\le3,\qquad F^2=0.
$$

The square-zero family gives a morphism $p:S\to B_0$ with connected fibres on $S$ itself. An indeterminacy point would force two general members to intersect. Its general fibre is smooth, so adjunction and the displayed degree interval give

$$
g(F)=2,\qquad K_SF=2.
\tag{10}
$$

Since $q(S)=0$, the base is $B_0\simeq\mathbf P^1$.

The involution preserves this fibration. Indeed, the image $F'=\iota(F)$ has the same canonical degree and square. Hodge index gives

$$
16=\bigl(K_S(F+F')\bigr)^2
\ge K_S^2(F+F')^2=4V(F\cdot F'),
$$

so $F\cdot F'=0$. Applying this to general members shows that the two fibrations coincide. The induced automorphism of the base is the identity: the fixed curve $C_S$ is horizontal, because a vertical component would satisfy $K_SC_S\le K_SF=2$, contrary to (2) and (6); its pointwise fixed image therefore covers the base.

The quotient surface thus has a fibration $\bar p:\Delta\to\mathbf P^1$. Riemann–Hurwitz on a general genus-two fibre says that its quotient genus is either zero or one. The total horizontal branch degree is respectively six or two.

## A rational quotient fibre is impossible

Suppose that the general fibre of $\bar p$ is rational. Contract vertical $(-1)$-curves to obtain a relatively minimal ruled surface

$$
\Delta\longrightarrow\Delta_0\simeq\mathbf F_e.
\tag{11}
$$

Let $B_i\sim2N_i$ denote the pushforward of the branch divisor at each stage. Some vertical branch components may themselves be contracted; the calculation keeps them. For one contraction $\beta:\Delta_i\to\Delta_{i-1}$ with exceptional curve $E$, write

$$
B_i=\beta^*B_{i-1}-(m-\varepsilon)E,
\qquad \varepsilon\in\{0,1\},
\qquad m-\varepsilon=2\ell.
\tag{12}
$$

Here $m$ is the multiplicity of $B_{i-1}$ at the blown-up point, and $\varepsilon$ records whether $E$ is a branch component. Divisibility by two makes $\ell$ an integer. Thus

$$
N_i=\beta^*N_{i-1}-\ell E,
\qquad
K_{\Delta_i}+N_i
=\beta^*(K_{\Delta_{i-1}}+N_{i-1})+(1-\ell)E.
\tag{13}
$$

Initially $K_\Delta+N$ is nef because its finite pullback is $K_S$. If it is nef at a given stage, its intersection with $E$ is $\ell-1\ge0$, and (13) shows that the pushed-down divisor is nef as well. Hence $\ell\ge1$ at every step.

The double-cover identities

$$
K_S^2=2(K_\Delta+N)^2,
\qquad
\chi(\mathcal O_S)
=2\chi(\mathcal O_\Delta)+\frac12N(N+K_\Delta)
\tag{14}
$$

follow from $K_S=\pi^*(K_\Delta+N)$ and $\pi_*\mathcal O_S=\mathcal O_\Delta\oplus\mathcal O_\Delta(-N)$, followed by surface Riemann–Roch. Equation (13) shows that each blowup subtracts $2(\ell-1)^2$ from the first expression and $\ell(\ell-1)/2$ from the second.

On $\mathbf F_e$, use a section $s$ with $s^2=-e$ and a fibre $f$. Since the branch degree is six, write $N_0=3s+bf$ and $d=2b-3e$. Direct intersection gives

$$
2(K_{\Delta_0}+N_0)^2=2d-8,
\qquad
2+\frac12N_0(N_0+K_{\Delta_0})=d-1.
$$

Eliminating $d$ after all blowups therefore yields

$$
\boxed{
K_S^2=2\chi(\mathcal O_S)-6
-\sum_i(\ell_i-1)(\ell_i-2)
\le2r-4.
}
\tag{15}
$$

Every summand is nonnegative because $\ell_i$ is an integer. This includes branch exceptional curves and does not assume a free canonical system. But $K_S^2=2V$ and $r\le V/3+2$ contradict (15). Consequently the involution of a general genus-two fibre must be bielliptic, with elliptic quotient.

## An elliptic quotient with one fixed curve is impossible

Assume now that $D$ is smooth along $C$. All singular points of $D$, if any, occur in exchanged pairs away from $C$. The resolution therefore has no fixed exceptional curve, and the complete fixed locus on $S$ is precisely $C_S$. Thus the branch divisor of (8) is one smooth rational curve

$$
B=\Gamma\simeq\mathbf P^1,
\qquad \Gamma\cdot\bar F=2,
\tag{16}
$$

where $\bar F$ is a general elliptic fibre on $\Delta$.

Contract vertical $(-1)$-curves to a relatively minimal genus-one fibration $\Delta_0\to\mathbf P^1$. The branch curve is horizontal, so none of these exceptional curves is a branch component. In (12) one has $\varepsilon=0$, and $m=2\ell$. At every stage the strict branch curve is an irreducible horizontal bisection. Its intersection with any vertical $(-1)$-curve is at most two: that curve occurs with positive multiplicity in a fibre, and all intersections with the other fibre components are nonnegative. Nefness in (13) gives $\ell\ge1$, hence

$$
\ell_i=1\qquad\text{at every contraction}.
\tag{17}
$$

In particular neither invariant in (14) changes in the numerical passage to $\Delta_0$. Write $\Gamma_0=2N_0$ for the pushed-down branch curve. Since $K_{\Delta_0}^2=0$ and $\chi(\mathcal O_{\Delta_0})=1$, eliminating $N_0^2$ in (14) gives

$$
K_S^2=4\chi(\mathcal O_S)-8+K_{\Delta_0}\Gamma_0.
\tag{18}
$$

The remaining intersection is nonpositive. Indeed the normalization of $\Gamma_0$ is the rational curve $\Gamma$, and it maps to the base with degree two. If $m_jF_j$ is a multiple fibre of the relatively minimal genus-one fibration, pulling back its Cartier divisor to this normalization shows that $m_j$ divides two. Each multiple fibre therefore has multiplicity two and contributes a ramification point to the degree-two map $\mathbf P^1\to\mathbf P^1$. Riemann–Hurwitz allows at most two such fibres.

The characteristic-zero canonical bundle formula gives

$$
K_{\Delta_0}\equiv-\bar F+\sum_j(m_j-1)F_j,
\qquad
K_{\Delta_0}\Gamma_0
=-2+\sum_j2\left(1-\frac1{m_j}\right)\le0.
\tag{19}
$$

This formula applies to relatively minimal genus-one fibrations without requiring a section; see [Seiler, *Global moduli for polarized elliptic surfaces*, Theorem 1.1](https://www.numdam.org/item/CM_1987__62_2_187_0.pdf#page=4). Combining (18) and (19) yields

$$
\boxed{K_S^2\le4r-4\le\frac{4V}{3}+4<2V.}
\tag{20}
$$

The final strict inequality holds already for $V>6$. This contradicts (5), proving that a normal canonical anti-divisor cannot be smooth along $C$. In particular a smooth anti-divisor is impossible.

The same calculation gives a slightly stronger corollary: a normal canonical residual divisor must have a vertical fixed exceptional curve above $C$. Otherwise every branch component on $\Delta$ is horizontal and rational, and their total fibre degree is two. They are therefore either one rational bisection or two rational sections. Every vertical contraction is still nonbranch, and the bound $B_i\cdot E\le2$ again proves $\ell_i=1$. In the bisection case (19) applies unchanged. In the two-section case no multiple fibre is possible, since its multiplicity would divide the degree one of a section; the canonical bundle formula then gives $K_{\Delta_0}B_0=-2$. Both cases retain (18)–(20) and are impossible. The nonexceptional fixed curve $C_S$ is horizontal, so the necessary vertical fixed curve is exceptional and lies above a point of $C$.

## Type of a remaining canonical point

Let $p\in C$ be a singular point of a normal canonical $D$. Analytic coordinates on the smooth threefold can be chosen so that

$$
\iota(x,y,t)=(-x,-y,t),\qquad C=(x=y=0).
\tag{21}
$$

The carried line bundle has trivial stabilizer character along $C$, since it descends through the quotient. In an invariant local frame the section $z$ therefore has an odd defining function

$$
f(-x,-y,t)=-f(x,y,t).
\tag{22}
$$

A Du Val equation has multiplicity two. Its nonzero quadratic term must consequently have the form $t(\alpha x+\beta y)$, of rank two. A surface double point with quadratic rank two is of type $A_n$. The parity of $n$ can be read without choosing an equivariant resolution. After making the quadratic term $xt$, solve $f_x=f_t=0$ for $(x,t)$ as analytic functions of $y$. Uniqueness gives $x(-y)=-x(y)$ and $t(-y)=t(y)$. The residual one-variable function is therefore odd. The splitting lemma identifies its order with $n+1$, so $n+1$ is odd and $n=2k\ge2$.

Thus the unresolved canonical case is forced to meet the fixed curve in $A_{2k}$ points. Exceptional fixed curves above such points are allowed; the preceding elliptic-quotient argument with a single branch curve does not remove them.

## Remaining scope

This removes freeness from the smooth anti-divisor exclusion and from the exclusion of normal canonical anti-divisors smooth along the fixed curve. For an arbitrary normal canonical anti-divisor it also forces a fibrewise bielliptic genus-two fibration, with no isolated fixed points on the minimal resolution, with singularities on $C$ of the specified even $A$ type, and with at least one vertical fixed exceptional curve above $C$.

The [component conductor-genus bound](anti-divisor-conductor-genus-bound.md) independently bounds the low-degree fibre genus for components that are nonnormal, noncanonical or multiple. Such components, and the canonical bielliptic case with exceptional fixed curves, remain outside the exclusion proved here. In that canonical residual case, vertical fixed exceptional curves become extra branch components on the quotient; their contractions can have $\ell\ge2$, so the bisection argument proving (17) no longer applies. No threefold fibration is constructed. The argument does not control the finite base scheme of $|L|$ or fill the general low-weight full-cone existence gap, and it gives no absolute volume or Hodge bound.

The [canonical pencil closure](even-cover-canonical-pencil-closure.md) now removes that entire normal canonical residual: Hodge index makes every Du Val exceptional curve vertical, and the descended Cartier pencil produces a fibred cover model. More generally, the [atomic eigenquadric argument](atomic-eigenquadric-lifting.md) excludes every normal anti-divisor in the actual atomic residual, while the [reflexive normalization-pencil criterion](reflexive-normalization-pencil-criterion.md) supplies an independent fibration mechanism for the normal case without atomicity. The surviving anti-divisor issue is therefore nonnormal, reducible or nonreduced; the [vertical conductor theorem](vertical-conductor-pencil-descent.md) additionally closes the integral genus-two degree-two case without a normality hypothesis.
