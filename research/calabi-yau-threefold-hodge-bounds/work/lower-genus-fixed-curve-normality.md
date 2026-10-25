# Fixed-curve normality in the lower-genus branch

Date: 2026-10-25. Status: new conductor-degree restriction, pending separate mathematical review. An integral actual anti-divisor with a rational or elliptic normalization ruling is regular at the generic point of the fixed curve. Its ruling therefore has rational base. Combined with fibre parity, this makes the earlier normalization-defect estimate unconditional and sharper in both remaining integral branches. If all components have lower-genus rulings, mixed multiplicities admit only a single smooth branch of multiplicity one, three or five, or two transverse smooth branches of multiplicities one and two, at the generic point of the fixed curve. In particular the reduced case is regular there.

## Result

Let $(U,L,\iota)$ be the actual even-scroll cover, let $C\simeq\mathbf P^1$ be its fixed curve, and retain

$$
L^3=2V,\qquad V\ge730,\qquad
LC=a=4(r-1),\qquad
r=\frac V3+\frac{c^{\dagger}}{12}-1\ge\frac V3-1.
\tag{1}
$$

Suppose its anti-invariant divisor $D=(z=0)$ is integral. On the minimal resolution of its normalization write

$$
\rho:S\longrightarrow D^{\nu}\longrightarrow D,
\qquad N=\rho^*(L|_D),\qquad
N\sim K_S+\Theta,\quad\Theta\ge0.
\tag{2}
$$

The last identity and the conductor interpretation of $\Theta$ are the [effective adjunction theorem](anti-divisor-conductor-genus-bound.md#effective-adjunction-on-a-minimal-resolution). Let $p:S\to B$ be one of the established connected-fibre fibrations, with general fibre $F$, and suppose $g(F)=0$ or $1$. Then

$$
\boxed{
D\text{ is regular at }\eta_C,\qquad
B\simeq\mathbf P^1,\qquad NF=2.
}
\tag{3}
$$

Here regularity at $\eta_C$ means regularity on a dense open subset of $C$; isolated singularities on $C$ are still allowed. The whole divisor remains nonnormal elsewhere in the residual atomic branch.

Put $q=h^0(S,N)-r$, the number of additional normalization sections. On the actual atomic cover,

$$
\boxed{
\begin{array}{c|c|c}
g(F)&\operatorname{rank}(p_*N)&q\text{ lower bound}\\ \hline
0&3&\left\lceil(r-6)/2\right\rceil\\
1&2&\left\lceil(r-4)/2\right\rceil
\end{array}}
\tag{4}
$$

No freeness assumption on $|L|$ is used. The known freeness of $|2L|$ is compatible with the argument but is not needed for (3)–(4).

## A canonical-intersection bound for a lower-genus ruling

Let $p:S\to B$ be any smooth projective surface with connected fibres and smooth general fibre $F$ of genus zero or one. Let $N$ be nef, with $e=NF>0$ and $W=N^2$. Then

$$
\boxed{
\begin{aligned}
g(F)=0&\quad\Longrightarrow\quad K_SN\ge-\frac We-2e,\\
g(F)=1&\quad\Longrightarrow\quad K_SN\ge-2e.
\end{aligned}}
\tag{5}
$$

For genus zero, contract vertical $(-1)$-curves until obtaining a relatively minimal ruled surface $S_0\to B$. At each contraction $\beta:S_i\to S_{i-1}$, write

$$
N_i=\beta^*N_{i-1}-b_iE_i,\qquad b_i=N_iE_i.
$$

The pushed-down divisor $N_{i-1}$ is nef. Indeed, its intersection with a curve is the intersection of $N_i$ with the strict transform, plus $b_i$ times the nonnegative multiplicity at the contraction point. Since $E_i$ occurs in a fibre and $N_i$ is nef,

$$
0\le b_i\le e.
\tag{6}
$$

The blowup formulas give

$$
K_{S_i}N_i+\frac{N_i^2}{e}
=K_{S_{i-1}}N_{i-1}+\frac{N_{i-1}^2}{e}
+b_i-\frac{b_i^2}{e}
\ge K_{S_{i-1}}N_{i-1}+\frac{N_{i-1}^2}{e}.
\tag{7}
$$

On the ruled endpoint, write a section as $s$, a fibre as $f$, $s^2=-n$, and $N_0\equiv es+bf$. Direct intersection gives

$$
K_{S_0}N_0+\frac{N_0^2}{e}=e(2g(B)-2)\ge-2e.
\tag{8}
$$

Equations (7)–(8) prove the first inequality in (5). This calculation allows reducible fibres and blowups at infinitely near points.

For genus one, pass similarly to the relatively minimal genus-one fibration $S_0\to B$. Its characteristic-zero canonical bundle formula is

$$
K_{S_0}\equiv
\bigl(2g(B)-2+\chi(\mathcal O_{S_0})\bigr)F
+\sum_j(m_j-1)F_j,
\tag{9}
$$

where $m_jF_j$ are the multiple fibres. This includes fibrations without a section; see [Seiler, Theorem 1.1, printed p. 189](https://www.numdam.org/item/CM_1987__62_2_187_0.pdf#page=4). One has $\chi(\mathcal O_{S_0})\ge0$: the topological Euler characteristic is the sum of the nonnegative Euler characteristics of the singular fibres, and Noether's formula uses $K_{S_0}^2=0$. Intersecting (9) with the nef $N_0$ gives $K_{S_0}N_0\ge-2e$. Each inverse blowup adds $b_i\ge0$ to the canonical intersection, proving the second inequality in (5).

Whenever $N=K_S+\Theta$ with $\Theta\ge0$, (5) yields the boundary budgets

$$
\boxed{
\begin{aligned}
g(F)=0&\quad\Longrightarrow\quad N\Theta\le\left(1+\frac1e\right)W+2e,\\
g(F)=1&\quad\Longrightarrow\quad N\Theta\le W+2e.
\end{aligned}}
\tag{10}
$$

These bounds concern the total $N$-degree of the boundary. They do not bound the number of components of $N$-degree zero.

## The conductor over the fixed curve is too expensive

Suppose the integral $D$ were not regular at $\eta_C$. With the invariant coefficient field and eigenparameters used in [the fibre-parity proof](anti-divisor-fibre-parity.md#a-pointwise-fixed-curve-survives-normalization), its completed transverse equation is a reduced plane equation

$$
f\in\mathbf C(C)[[x,y]],\qquad
f(-x,-y)=-f(x,y).
\tag{11}
$$

Its multiplicity $m$ is odd. Nonregularity excludes $m=1$, so $m\ge3$.

After extending the coefficient field to an algebraic closure, let $c_j$ be the conductor orders on its geometric branches. The plane-curve identities give

$$
\sum_jc_j=2\delta(f)\ge m(m-1)\ge6.
\tag{12}
$$

The first equality is Gorenstein conductor duality; the inequality follows because the first point blowup already contributes $m(m-1)/2$ to $\delta$. See [Greuel–Lossen–Shustin, Proposition 3.34 and formula (3.4.5), printed p. 208](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/greuel.pdf#page=219), and [formula (3.4.12), printed p. 214](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/greuel.pdf#page=225). These algebraic identities hold over the characteristic-zero function field after geometric base change.

Let $A_\alpha\subset S$ be the prime curves lying over $C$, let $d_\alpha=\deg(A_\alpha\to C)$, and let $c_\alpha$ be the corresponding conductor coefficient. Counting residue degrees recovers the geometric sum:

$$
\sum_\alpha c_\alpha d_\alpha=\sum_jc_j\ge6.
\tag{13}
$$

Projection formula and nefness give

$$
N\Theta\ge\sum_\alpha c_\alpha NA_\alpha
=a\sum_\alpha c_\alpha d_\alpha
\ge6a=24(r-1)\ge8V-48.
\tag{14}
$$

In particular, branch monodromy cannot reduce this bound: a curve on the normalization covering $C$ with degree greater than one contributes that degree in (13).

Before using fibre parity, one already knows $W=2V$ and $1\le e\le3$. The genus-zero bound (10) is at most $4V+6$, and the genus-one bound is at most $2V+6$. Both contradict (14) for $V\ge730$. Thus $D$ is regular at $\eta_C$.

## Rational base and the exact fibre degree

Generic regularity gives a unique strict transform $C_S$ of $C$ on $S$, birational to $C$. Its normalization is rational and

$$
NC_S=a>e.
\tag{15}
$$

Every component of a fibre has $N$-degree at most $e$. Thus $C_S$ is horizontal, and its normalization maps nontrivially to $B$. This proves $B\simeq\mathbf P^1$.

The [integral fibre-parity theorem](anti-divisor-fibre-parity.md) gives $e=2$. There is also a direct argument once (15) is available. Hodge index gives $F\cdot\iota(F)=0$, since

$$
2N^2(F\cdot\iota(F))\le4e^2<2N^2.
$$

Hence the involution preserves the ruling. It fixes $C_S$ pointwise, so it acts trivially on the base. On the general fibre it acts nontrivially. The actual line bundle $L$ is pulled back from the threefold quotient; consequently $N|_F$ is pulled back from a line bundle on $F/\langle\iota\rangle$. Its degree is even, and $1\le e\le3$ forces $e=2$.

The quotient of the general fibre is rational in either case: this is immediate for a rational fibre, and follows from Riemann–Hurwitz for an elliptic fibre with the fixed points supplied by $C_S$. No descent of the ruling through the conductor is asserted.

## Sharper normalization defect

The [atomic eigenquadric lemma](atomic-eigenquadric-lifting.md#rational-base-lemma) now applies without a separate hypothesis on the base. It gives

$$
r\le2q+2k,\qquad k=h^0(F,N|_F).
\tag{16}
$$

For genus zero and degree two, $k=3$; for genus one and degree two, $k=2$. This proves (4). If $\mathcal Q=\nu_*\mathcal O_{D^{\nu}}/\mathcal O_D$, the established vanishing $H^1(D,L|_D)=0$ also gives

$$
q=h^0\bigl(D,\mathcal Q\otimes L|_D\bigr).
\tag{17}
$$

Thus a linearly growing normalization defect remains necessary even though the conductor cannot contain $C$. After $e=2$, (10) sharpens to $N\Theta\le3V+4$ in genus zero and $N\Theta\le2V+4$ in genus one.

## Mixed support with lower-genus component

Suppose every component in

$$
D=\sum_{i=1}^sm_iD_i
\tag{18}
$$

has a normalization ruling of genus zero or one. The existing component theorem gives $\sum_i m_i\le6$. On its minimal normalization resolution $S_i$, put $N_i=\rho_i^*(L|_{D_i})$, $W_i=N_i^2$, $e_i=N_iF_i\in\{1,2,3\}$, and

$$
N_i=m_iK_{S_i}+\Delta_i,
\qquad
\Delta_i=m_i\Theta_i+\rho_i^*\!\left(\left.\sum_{j\ne i}m_jD_j\right|_{D_i}\right)\ge0.
\tag{19}
$$

Equation (5) gives the common bound

$$
N_i\Delta_i
\le\left(1+\frac{m_i}{e_i}\right)W_i+2m_ie_i.
\tag{20}
$$

Since $\sum_i m_iW_i=L^3=2V$, $m_i\ge1$ and $1\le e_i\le3$, summation gives

$$
\boxed{
\sum_iN_i\Delta_i
\le\sum_iW_i+\sum_i m_iW_i+6\sum_i m_i
\le4V+36.
}
\tag{21}
$$

Let $b_C$ be the sum of the coefficients over $C$ in all the $\Delta_i$, counted with their finite residue degrees over $C$. Projection formula gives $ab_C\le\sum_iN_i\Delta_i$. The lower bound $a\ge4V/3-8$ in (1) implies $4a>4V+36$ throughout the present range. Therefore

$$
\boxed{b_C\le3.}
\tag{22}
$$

This has a precise local consequence. Over the algebraic closure of $\mathbf C(C)$, write the transverse equation as a product of distinct irreducible plane branches $f_\beta$ with multiplicities $n_\beta$. Let $\delta_\beta$ be the delta invariant of one branch and $I_{\beta\gamma}$ the intersection multiplicity of two branches. The branch conductor formula and (19) give

$$
b_C=2\sum_\beta n_\beta\delta_\beta
+\sum_{\beta<\gamma}(n_\beta+n_\gamma)I_{\beta\gamma}.
\tag{23}
$$

When two branches belong to the same global prime component, their common multiplicity contributes twice to their intersection term, exactly as in that component's conductor. For branches in distinct global components, the two restrictions in (19) contribute their two multiplicities. Thus (23) also covers branch monodromy.

There are at most two geometric branches, since three would contribute at least six through the pairwise terms. If there are two, the involution cannot exchange them: exchanged branches have equal multiplicities and equal orders, making the total order of the anti-invariant equation even. Hence every remaining branch is invariant.

An invariant irreducible branch is smooth here. Indeed, the nontrivial involution on its normalization can be written $t\mapsto-t$. Its two ambient coordinate series are odd, so its multiplicity is odd. A singular such branch has multiplicity at least three and therefore $2\delta_\beta\ge6$, contradicting (22)–(23).

With two smooth branches, (23) becomes $b_C=(n_1+n_2)I_{12}\le3$. Their total multiplicity is odd, so necessarily $(n_1,n_2)=(1,2)$ up to order and $I_{12}=1$. With one smooth branch, its multiplicity is odd and at most six, hence is one, three or five. We obtain

$$
\boxed{
\text{At }\eta_C:\quad
\begin{cases}
\text{one smooth branch with multiplicity }1,3\text{ or }5;\quad\text{or}\\
\text{two transverse smooth branches with multiplicities }1\text{ and }2.
\end{cases}}
\tag{24}
$$

In the two-branch case the distinct multiplicities prevent residue-field monodromy from exchanging the branches. In the one-branch case there is no nontrivial residue extension. Thus each geometric branch in (24) belongs to a unique prime component, regular at $\eta_C$, and maps birationally onto $C$ on its normalization. Each such component is invariant under $\iota$.

Its strict transform of $C$ is rational and horizontal, so its ruling has base $\mathbf P^1$. Hodge index still makes this ruling invariant: the component degree floor gives $W_i\ge r-3>18$, which suffices for $F_i\cdot\iota(F_i)=0$. The quotient-pullback argument then gives $N_iF_i=2$.

In particular, if $D$ is reduced, only the single multiplicity-one alternative in (24) remains: $D$ is regular at $\eta_C$ and exactly one component contains $C$. No defect bound like (4) is asserted for an individual component of a reducible divisor, since the restriction sequence used in the eigenquadric lemma concerns the whole integral divisor.

## Remaining scope

Together with fibre parity and the genus-two conductor descent, this locates every surviving integral anti-divisor in the rational-base alternatives $(g,e)=(0,2)$ and $(1,2)$, with the sharp defect bounds (4), and with no conductor curve equal to $C$. Horizontal conductor elsewhere can still obstruct descent of the ruling. The argument neither removes the degree-one base scheme nor bounds $V$.

For mixed support, (21)–(24) require every component to have a lower-genus ruling; a mixture containing a genus-two component is not treated. The multiplicity-three and multiplicity-five alternatives in (24) are intermediate local patterns along $C$ and allow other global components away from $C$. The existing exclusion of a pure multiple of one prime does not by itself eliminate them.

## Subsequent quotient consequence and weighted component count

The [quotient-polarization theorem](anti-divisor-quotient-polarization-bound.md) now excludes the integral elliptic alternative and the extra mixed multiplicity patterns in (24). Thus an integral residual anti-divisor has a rational degree-two ruling over $\mathbf P^1$, while an anti-divisor all of whose components have lower-genus rulings is regular at $\eta_C$: exactly one prime $P$ contains $C$, with multiplicity one. Other components away from $C$ remain possible.

There is a further numerical consequence in the residual atomic branch. The quotient theorem gives

$$
L^2P\ge\frac{a-4}{2}=2(r-2).
$$

Every other prime has $L^2$-degree at least $r-2$ by atomicity. Put $M=\sum_i m_i$. Since $P$ occurs with multiplicity one,

$$
2V=\sum_i m_iL^2D_i\ge(M+1)(r-2).
\tag{25}
$$

But $7(r-2)\ge7V/3-21>2V$ for $V\ge730$. Consequently

$$
\boxed{\sum_i m_i\le5}
\tag{26}
$$

whenever every component has a rational or elliptic normalization ruling. This improves the earlier weighted component cap of six in precisely that sector. It does not exclude mixed support away from $C$ or a mixture containing a genus-two component.

The subsequent [mixed component reduction](mixed-anti-divisor-component-reduction.md) supplies the genus-two canonical bound and extends generic regularity along $C$ and the weighted cap of five to arbitrary component genera. The [mixed vertical-conductor theorem](mixed-vertical-conductor-pencil-descent.md) excludes every degree-two genus-two component. Outside the additional accepted volume-at-most-forty-eight branch, proper components are uniruled and any surviving genus-two components are exchanged degree-three pairs over rational bases. Components away from $C$ remain possible.
