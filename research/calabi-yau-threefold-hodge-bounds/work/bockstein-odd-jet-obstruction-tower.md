# The odd-jet obstruction of a split first extension

Date: 2026-10-25. Status: new cotangent-cohomology and graded-algebra deductions, pending separate mathematical review. The main result identifies the actual primary obstruction as the Bockstein of the cubic odd jet. A stronger finite evenization hypothesis gives an explicit algebraic integration. The latter hypothesis is not deduced from primary vanishing.

## Result

Use the actual ring and split-first-jet setup of [the canonical surface jet dichotomy](canonical-surface-extension-jet-dichotomy.md). Thus $R$ is the full threefold section ring, $s\in R_1$ is regular, $A=R/(s)$, and a chosen splitting supplies

$$
\delta:R\longrightarrow A,
\qquad\deg\delta=-1,\qquad\delta(s)=1,
\qquad0\ne\eta=\partial\delta\in T_R^1(-2).
$$

Choose homogeneous lifts of a complex basis of $A$, including the unit, with $\delta(e_\alpha)=0$. They identify $R$ with the free $\mathbf C[s]$-module $A\otimes\mathbf C[s]$. Write its commutative multiplication in this fixed module as

$$
\mu(s)=\mu_0+s^2\mu_2+s^3\mu_3+\cdots.
\tag{1}
$$

Each coefficient is a normalized symmetric complex bilinear map on $A$, of internal degree minus its index. Each fixed product has only finitely many coefficients. The vanishing of $\mu_1$ records the chosen splitting.

The cubic coefficient is a cocycle and defines $[\mu_3]\in T_A^1(-3)$. There is a natural coefficient Bockstein

$$
\partial_j:T_A^1(-j)\longrightarrow T_R^2(-j-1),
\qquad j\ge2.
\tag{2}
$$

With the associator and boundary conventions fixed below, the actual primary obstruction is

$$
\boxed{P(\eta)=-\frac32\,\partial_3[\mu_3].}
\tag{3}
$$

In particular,

$$
\boxed{
P(\eta)=0
\quad\Longleftrightarrow\quad
[\mu_3]\in\operatorname{im}\!\left[T_R^1(-3)\longrightarrow T_A^1(-3)\right].
}
\tag{4}
$$

The map in (4) is restriction of a negative-weight deformation with the parameter $s$ fixed. In these weights fixing $s$ introduces no extra tangent choice. Equation (4) does not require $[\mu_3]=0$.

There is a stronger sufficient criterion for complete integration. In the actual presentation with generator weights at most four and relation weights at most eight, suppose that the odd coefficients at orders three, five, and seven can successively be killed by homogeneous module-coordinate changes, leaving earlier coefficients unchanged. Then the chosen nonzero class $\eta$ admits an explicit flat algebraic deformation with parameter of weight two. Equivalently, it is enough that the three successive odd cocycle classes vanish, after normalizing the preceding odd terms. No odd term beyond seven has to be eliminated separately.

## Relative and absolute cotangent cohomology

Put $B=\mathbf C[s]$ and $L^{\mathrm{rel}}=L_{R/B}$. Cotangent transitivity gives

$$
R\,ds\longrightarrow L_{R/\mathbf C}
\longrightarrow L^{\mathrm{rel}}\longrightarrow R\,ds[1].
$$

Since $R\,ds$ is free in degree zero, the resulting comparisons are

$$
T^2_{R/B}(k)\simeq T_R^2(k)\quad\text{for every }k,
\qquad
T^1_{R/B}(k)\simeq T_R^1(k)\quad(k\le-2).
\tag{5}
$$

For the second assertion, the only preceding extra term is $\operatorname{Hom}_R(R\,ds,R)_k=R_{k+1}$, which is zero in the stated range. See [Stacks, cotangent transitivity](https://stacks.math.columbia.edu/tag/08QR).

Flat base change identifies $L^{\mathrm{rel}}\otimes_R^{\mathbf L}A$ with $L_{A/\mathbf C}$; see [Stacks, Lemma 92.6.2](https://stacks.math.columbia.edu/tag/08QQ). Apply $R\operatorname{Hom}_R(L^{\mathrm{rel}},-)$ to

$$
0\longrightarrow R(-1)\xrightarrow{\ s\ }R\longrightarrow A\longrightarrow0.
$$

Together with (5), this gives the exact sequence

$$
T_R^1(-j)\longrightarrow T_A^1(-j)
\xrightarrow{\partial_j}T_R^2(-j-1)
\xrightarrow{\ s\ }T_R^2(-j)
\qquad(j\ge2).
\tag{6}
$$

Thus the target of (2) is the actual absolute obstruction module. There is no cancellation of multiplication by $s$ in (6).

For the calculations, use normalized Harrison cochains over $B$. The underlying module of $R$ is free over $B$, and reduction of these cochains modulo $s$ gives the corresponding complex for $A$. In characteristic zero this is the commutative deformation complex computing the relevant cotangent cohomology; its relation to André–Quillen cohomology is recalled in [Altmann–Sletsjøe, §1.1](https://www.math.fu-berlin.de/altmann/PAPER/aq.pdf). The general obstruction and lift interpretation is [Stacks, Lemma 92.16.1](https://stacks.math.columbia.edu/tag/08SM).

Define the associator by $\operatorname{Assoc}(\mu)(a,b,c)=\mu(\mu(a,b),c)-\mu(a,\mu(b,c))$, and let $L_\mu$ be its linearization. We choose the boundary sign so that a cocycle $\alpha$ on $A$, with regular lift $\widetilde\alpha$ to $R$, satisfies

$$
\partial[\alpha]
=\left[\frac{L_\mu\widetilde\alpha}{s}\right].
\tag{7}
$$

The numerator is divisible by $s$ because $\alpha$ is a cocycle. We use compatible signs for the first Bockstein so that $\eta=[\mu'/s]$; the opposite convention is handled by changing the integration parameter $t$ to $-t$. Reversing the deformation-complex sign changes the displayed Bockstein signs consistently and does not affect any vanishing criterion.

## The primary obstruction is the cubic residue

Associativity of (1) at degree three gives $L_{\mu_0}(\mu_3)=0$: the only possible cross term uses $\mu_1$, which is zero. Hence the class in (3) is defined even if $\mu_2\ne0$.

Set

$$
\nu=\frac{\mu'(s)}s
=2\mu_2+3s\mu_3+4s^2\mu_4+\cdots.
$$

It is a regular cocycle representing the chosen $\eta$. With

$$
O(\nu)(a,b,c)=\nu(\nu(a,b),c)-\nu(a,\nu(b,c)),
$$

differentiating associativity twice in the form used in the jet dichotomy gives

$$
L_\mu(\nu')=-2sO(\nu),
\qquad\nu'(0)=3\mu_3.
\tag{8}
$$

Applying (7) to the regular cochain $\nu'$ gives $3\partial_3[\mu_3]=-2[O(\nu)]$. The latter class is the primary obstruction to the actual tangent $\eta$ under (5), proving (3). Exactness of (6) proves (4).

The lift criterion also constructs a regular second-order correction. If (4) holds, choose a regular relative cocycle $\rho$ of degree minus three whose reduction has class $3[\mu_3]$. Adjust it by the boundary of a lifted one-cochain so that its reduction equals $3\mu_3$ as a cochain. Then

$$
\tau_2=\frac{\nu'-\rho}{2s}
\tag{9}
$$

is regular and satisfies $L_\mu(\tau_2)=-O(\nu)$. Therefore $\mu+t\nu+t^2\tau_2$ is associative modulo $t^3$. Formula (9) uses an actual lift of the cubic class; it does not divide an obstruction class by a nonzerodivisor in its cohomology module.

If the stronger condition $[\mu_3]=0$ holds, a homogeneous change of module coordinates starting at $s^3$ makes $\mu_3=0$. This preserves the chosen first splitting and hence the class $\eta$. In that normalization one may take $\rho=0$, so the simple correction $\nu'/(2s)$ is regular. A nonzero liftable $[\mu_3]$ instead requires the correction in (9) and need not admit this even normalization.

## The regular part of the square-root flow

On $R[s^{-1}]$ consider coefficient differentiation by

$$
\mathcal D=s^{-1}\frac{d}{ds}.
$$

The formal substitution $s\mapsto\sqrt{s^2+2t}$ gives an associative commutative multiplication

$$
\Psi(t)=\mu(\sqrt{s^2+2t})
=\sum_{n\ge0}t^n\psi_n,
\qquad
\psi_n=\frac{\mathcal D^n\mu}{n!}.
\tag{10}
$$

In general these coefficients are Laurent cochains in $s$. The expression is not automatically a deformation over $R$.

Suppose that, in the chosen current normalization,

$$
\mu_1=\mu_3=\cdots=\mu_{2N-1}=0.
\tag{11}
$$

Then $\psi_0,\ldots,\psi_N$ are regular. Indeed, $\mathcal D^n(s^j)=j(j-2)\cdots(j-2n+2)s^{j-2n}$; an even power becomes zero before a negative exponent occurs, and the first allowed odd power is $s^{2N+1}$. Therefore (10) supplies an actual flat deformation modulo $t^{N+1}$, with first tangent $\eta$.

The next coefficient has at most a simple pole, with residue

$$
\left.s\psi_{N+1}\right|_{s=0}
=c_N\mu_{2N+1},
\qquad c_N=\frac{(2N+1)!!}{(N+1)!}.
\tag{12}
$$

The odd coefficient $\mu_{2N+1}$ is again a cocycle on $A$: in the associativity equation of that odd weight every lower cross term has an odd factor excluded by (11). Let $\mathfrak o_{N+1}$ be the obstruction to extending this particular regular order-$N$ flow. The coefficient of $t^{N+1}$ in associativity reads $L_\mu\psi_{N+1}+O_{N+1}=0$, so (7) and (12) give

$$
\boxed{
\mathfrak o_{N+1}
=-c_N\,\partial_{2N+1}[\mu_{2N+1}]
\in T_R^2(-2N-2).
}
\tag{13}
$$

Every obstruction in this normalized flow tower is thus killed by a single $s$, rather than merely by a growing power. Its vanishing is equivalent to lifting the indicated odd class from $T_R^1(-2N-1)$.

For reference, the first three constants are $c_1=3/2$, $c_2=5/2$, and $c_3=35/8$. Formula (13) describes the stated flow after the preceding odd coefficients have actually been removed. If an earlier obstruction was killed using a nonzero lift as in (9), the resulting integration has different higher corrections; (13) must not be applied to it without deriving those corrections anew.

## The finite evenization criterion

At each odd stage satisfying (11), the equality $[\mu_{2N+1}]=0$ permits a homogeneous module-coordinate change beginning at $s^{2N+1}$ that removes that coefficient. The change is invertible: its coefficient lowers the $A$-degree, so its inverse is finite in each homogeneous degree. It does not affect earlier coefficients or the original first splitting.

Suppose this succeeds at orders three, five, and seven. Modulo $s^9$, multiplication is then even in $s$. Consequently the rule

$$
\sigma_8(s)=-s,\qquad \sigma_8(e_\alpha)=e_\alpha
$$

defines a graded involution of $R/(s^9)$, inducing the identity on $A$.

The following finite-presentation observation upgrades it to an actual involution. If a positively graded algebra has generators of degree at most $G$ and defining relations of degree at most $N\ge G$, every graded involution of $R/(s^{N+1})$ sending $s$ to $-s$ lifts uniquely to $R$. Each generator image has a unique lift in its degree, because $(s^{N+1}R)_d=0$ for $d\le N$. Each defining relation vanishes after substitution modulo $s^{N+1}$ and has degree at most $N$, so it vanishes exactly. The lifted endomorphism squares to the identity on the generators by the same degree argument.

The [actual quartic-ring presentation](quartic-ring-negative-cotangent-cutoff.md) has $G=4$ and $N=8$. Thus $\sigma_8$ lifts to a graded involution $\sigma$ of $R$. Averaging lifts by $(1+\sigma)/2$ provides a homogeneous invariant $\mathbf C[s]$-basis reducing to the chosen basis of $A$. In this basis the full multiplication is even:

$$
\mu(s)=\overline\mu(s^2).
\tag{14}
$$

This is why only three successive odd classes are required. It is stronger than a finite obstruction-cutoff argument: the bounded relation weights force an exact symmetry once the requisite truncated symmetry exists.

## An explicit algebraic integration

Under (14), define

$$
\mu_t(s)=\overline\mu(s^2+2t),\qquad\deg t=2.
\tag{15}
$$

All coefficients are polynomial and associativity follows by substitution. The underlying module is free over $\mathbf C[s,t]$, so (15) is flat and its tangent is $2\overline\mu'(s^2)=\mu'(s)/s=\nu$.

There is also a finite algebra description. Put $S=R^\sigma$ and $u=s^2\in S_2$. The invariant basis gives

$$
R=S\oplus sS\simeq S[z]/(z^2-u),
\qquad\deg z=1.
$$

Choose invariant homogeneous lifts of algebra generators of $A$. Together with $s$ they generate $R$ by graded induction, and together with $u$ they generate $S$. Thus $S$ is finitely generated. The desired algebraic deformation is

$$
\boxed{
\mathcal R=S[z,t]/(u-z^2-2t),\qquad
\mathcal R/(t)\simeq R.
}
\tag{16}
$$

The freeness of $S$ over $\mathbf C[u]$, visible in the invariant basis, shows directly that (16) is free over $\mathbf C[z,t]$ and hence flat over $\mathbf C[t]$. It integrates the original Bockstein class because all preceding normalizations preserved the chosen splitting. No formal square root remains in (16).

## Interaction with the accepted cutoffs

In the actual Chern-ceiling branch, $T_R^1(-j)=0$ for $j\ge7$. Exactness of (6) therefore makes $\partial_j$ injective in those weights. Whenever the normalization (11) is in place and $2N+1\ge7$, equation (13) gives

$$
\mathfrak o_{N+1}=0
\quad\Longleftrightarrow\quad[\mu_{2N+1}]=0.
\tag{17}
$$

In particular, after killing the cubic and quintic odd classes, vanishing of the order-four obstruction is equivalent to eliminating the septic odd class. The finite evenization theorem then gives the full algebraic integration (16). The cubic and quintic stages retain their potentially nonzero lift spaces $T_R^1(-3)$ and $T_R^1(-5)$; primary or third-order obstruction vanishing alone does not supply the stronger evenization hypotheses there.

Separately, $T_R^2(-j)=0$ for $j\ge13$ makes every weight-two obstruction after order six vanish. This permits continuation of any already constructed deformation through that order, but does not remove the earlier obstruction groups or establish the evenization conditions.

These are criteria and exact obstruction formulas for the actual nonzero class supplied by a split first jet. No assertion is made that its cubic or quintic odd class vanishes or lifts. The existing complete negative-tangent vanishing for $c\le V/8$ excludes the split-first-jet branch in that subrange; the construction is not a source of tangents there. Neither the necessary lift criterion (4) nor the conditional integration (16) alone gives an unrestricted volume or Hodge bound.

## A later first jet kills the quadratic primary

Suppose the actual first nontrivial surface-extension order is $q\ge3$. Choose the preceding trivialization, so that $\mu_1=\cdots=\mu_{q-1}=0$. The [higher Bockstein construction](canonical-section-first-jet-and-finite-window.md#a-trivial-preceding-jet-produces-a-negative-tangent) is represented in this normalization by

$$
\nu_q=\frac{\mu'}{s^{q-1}},\qquad
0\ne\xi_q=[\nu_q]\in T_R^1(-q),\qquad
\eta_2=s^{q-2}\xi_q.
\tag{18}
$$

Here $\eta_2$ is the canonical weight-minus-two Bockstein for the induced first splitting. Differentiation of the relative cocycle identity $L_\mu\nu_q=0$, using $\mu'=s^{q-1}\nu_q$, gives

$$
L_\mu(\nu_q')=-2s^{q-1}O(\nu_q),
\qquad s^{q-1}P(\xi_q)=0.
\tag{19}
$$

All these representatives are $\mathbf C[s]$-bilinear. Hence their associators satisfy $O(s^{q-2}\nu_q)=s^{2q-4}O(\nu_q)$ directly. Since $2q-4\ge q-1$, equation (19) proves

$$
\boxed{q\ge3\quad\Longrightarrow\quad P(\eta_2)=0.}
\tag{20}
$$

There is an explicit regular second correction:

$$
\tau_2=\frac12s^{q-3}\nu_q',\qquad
L_\mu(\tau_2)=-O(s^{q-2}\nu_q).
\tag{21}
$$

For $q=3$, the same conclusion follows from (4), because $\nu_3\bmod s=3\mu_3$ makes $[\mu_3]$ the restriction of $\xi_3/3$. The unmodified localized square-root flow still has a pole in its second coefficient: $\nu_2'/(2s)$ need not be regular. Subtracting the localized cocycle $\nu_3/(2s)$ removes that pole, since $\nu_2=s\nu_3$ and $(\nu_2'-\nu_3)/(2s)=\nu_3'/2$. Thus failure of the particular flow coefficient to be regular does not contradict the existence of the regular correction (21). For $q\ge4$, the chosen normalization already has $\mu_3=0$. This is primary vanishing for the actual canonical class, with the fixed-parameter bilinearity retained; it does not assert complete integration or eliminate its higher obstructions. The accompanying consequences for multiplication by linear sections are recorded in [canonical-section maximal variation](canonical-section-maximal-variation.md).

There is one further finite-order consequence. If $q\ge5$, then $\mu_1=\cdots=\mu_4=0$, so the flow coefficients $\psi_1$ and $\psi_2$ in (10) are regular. Put $\widetilde\nu_5=\mu'/s^4$; this is a regular relative cocycle, whether or not the first nontrivial order equals five. The coefficient $\psi_3$ has at most a simple pole, and its residue is $5\mu_5/2$. Hence

$$
\tau_3=\psi_3-\frac{\widetilde\nu_5}{2s}
=\frac{\mu'''}{6s^3}-\frac{\mu''}{2s^4}
\quad\text{is regular},\qquad
\mu+t\psi_1+t^2\psi_2+t^3\tau_3
\quad\text{is associative modulo }t^4.
\tag{22}
$$

Indeed the subtracted Laurent cochain is a cocycle, and its residue is also $5\mu_5/2$. It therefore changes neither the third-order associativity equation nor the first two coefficients, while cancelling the possible pole. When $q\ge6$, the unmodified $\psi_3$ was already regular; the same formula remains valid. This proves existence of a third-order lift for the canonical weight-minus-two tangent when $q\ge5$. Since the chosen third correction can differ from the original flow, no conclusion about its fourth obstruction is inferred from (13) without a new calculation.
