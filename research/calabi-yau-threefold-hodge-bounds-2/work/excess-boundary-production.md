# A marked boundary with nonzero adjoint excess

Date: 2026-10-28. Starting state: `54d1800`. Status: a new conditional replacement for vanishing excess, together with an actual preparation of cubic source branch valuations; proofs below are pending separate mathematical review. Effectivity and complete branch marking are not proved universally. The preceding `rc-branch-production.md` and `rc-canonical-surface.md` remain unchanged.

## Result

Use the actual pencil construction of [rc-branch-production.md](rc-branch-production.md). Thus

$$
\pi:W\to X,\qquad q:W\to Q,
\qquad K_W^{\Omega}=q^*C+Z,
\qquad C,Z\ge0,
\tag{1}
$$

where $X$ is the original smooth strict Calabi–Yau threefold, $Q$ is a smooth rationally connected model of its actual canonical image field $R$, and $2\le d=[\mathbf C(X):R]\le4$. The pullback $q^*C$ is $\pi$-exceptional, and $h^0(Q,mC)=1$ for all $m\ge0$. Let $\Delta$ be the ordinary averaged branch divisor of the finite Stein map to $Q$, and put

$$
\zeta=\frac1d q_*Z,
\qquad
\boxed{\Lambda=\Delta-\zeta.}
\tag{2}
$$

**Theorem A.** The sub-pair $(Q,\Lambda)$ is always $1/d$-lc, and

$$
\boxed{K_Q+\Lambda\sim_{\mathbf Q}C.}
\tag{3}
$$

Assume, in addition, that

$$
\boxed{\Lambda\ge0,}
\tag{4}
$$

and that every prime in the full divisorial branch support of $F/R$ which is not contained in $C$ has strictly positive coefficient in $\Lambda$. Then the original smooth sources are uniformly Hodge bounded. Nonzero $q_*Z$ is permitted.

The new proof runs the ordinary effective-boundary MMP of $(Q,\Lambda)$ and bounds the canonical volume of the normal closure using its fully marked branch support. It does not assert a finite canonical source endpoint when $q_*Z\ne0$.

**Theorem B.** Suppose $d=3$ and $F/R$ is non-Galois, with normal closure $L/R$ and group $S_3$. After making the **full** branch support together with $\operatorname{Supp}\Lambda$ simple normal crossing on a smooth projective target model, every prime divisor of the original $X$ branched in $L/F$ restricts to a prime divisor of that target. There are no remaining source branch divisors hidden over target curves or points.

At such a prime, its coefficient in $\Lambda$ is exactly $1/3$ or $0$. In the zero case its companion cubic sheet is the ordinary blowup valuation of a curve on $X$, and the source branch divisor is birationally ruled. In particular, a negative coefficient never lies beneath an actual source branch divisor of $L/F$.

Theorem B is an actual model preparation, not an effectivity or branch-degree bound. It does not bound the number of target branch components, and the ruled zero-coefficient components remain unmarked by $\Lambda$.

The same generic fixed divisor occurs in [elliptic-canonical-cover-constraint.md](elliptic-canonical-cover-constraint.md). Its nonvanishing result shows that the earlier condition $q_*Z=0$ is unavailable for the actual cubic nonruled geometric-genus-zero image with $p_g\ge30$, including the general-type and properly elliptic sectors. The replacement (4) therefore genuinely has to allow nonzero excess; no nonemptiness or universal production of its hypotheses is claimed.

## Provenance

The norm sub-boundary, the actual pencil divisor $C$, and the effective excess $Z$ are inherited from [rc-branch-production.md](rc-branch-production.md#the-norm-boundary-separates-ramification-and-extraction). The cubic trace inequality is already proved in [cubic-resolvent-geometry.md](cubic-resolvent-geometry.md); its application to $\Lambda$ and the branch preparation below are the new uses here. The finite monomial argument is the established [log-smooth extraction-list mechanism](extraction-production.md#finite-list-from-a-log-smooth-norm-boundary), now applied to the source branch valuations identified by the trace.

For local tame covering structure, use [Abramovich–Denef–Karu, *Weak toroidalization over non-closed fields*, Lemma 3.3](https://personal.math.ubc.ca/~karu/papers/weaktor.pdf): over a smooth normal-crossing branch pair, the finite Galois cover is toroidal and its local stabilizers are abelian. Over $\mathbf C$, the same fact follows directly from the abelian fundamental group of the complement of coordinate hyperplanes in a small polydisc.

The marked-pair boundedness input is [Chen–Di Cerbo–Han–Jiang–Svaldi, Theorem 1.6](https://arxiv.org/pdf/1804.09127#page=3). The final transfer from bounded normalized general-type cover volume is [normal-closure-volume.md, Theorem B](normal-closure-volume.md#bounded-normalized-volume-does-bound-the-intermediate-source). The nongeneral-type case uses [non-general-type-normal-closure.md](non-general-type-normal-closure.md). These inherited implications are used at their recorded scope, without another proof audit.

## Automatic discrepancy control despite negative coefficients

Let $\Gamma=\Delta-C-\zeta$ be the canonical norm sub-boundary. The inherited norm formula gives, for a divisorial valuation $u$ of $R$ and extensions $v_i$ in $F$,

$$
A_{Q,\Gamma}(u)=\frac1d\sum_i f_iA_X(v_i),
\qquad \sum_i r_if_i=d.
\tag{5}
$$

Here $r_i$ and $f_i$ are ramification indices and residue degrees. Since $\Lambda=\Gamma+C$, equation (1) gives

$$
\begin{aligned}
A_{Q,\Lambda}(u)
&=\frac1d\sum_i f_i\bigl(A_X(v_i)-r_i u(C)\bigr)\\
&=\frac1d\sum_i f_i\bigl(A_W(v_i)+v_i(Z)\bigr)
\ge\frac1d.
\end{aligned}
\tag{6}
$$

This uses smoothness of $W$ and effectivity of $Z$, not vanishing of $q_*Z$. The norm relation also gives

$$
d(K_Q+\Lambda-C)\sim0.
\tag{7}
$$

At a prime $D\subset Q$, set $c_D=\operatorname{mult}_D C$ and

$$
z_i=A_X(v_i)-1-r_i c_D\ge0.
$$

The coefficient is explicitly

$$
\boxed{
\lambda_D
=1-\frac1d\sum_i f_i(z_i+1)
=\Delta_D-\frac1d\sum_i f_i z_i.
}
\tag{8}
$$

Thus every coefficient belongs to $d^{-1}\mathbf Z$, every positive coefficient is at least $1/d$, and $\lambda_D\le\Delta_D\le1-1/d$. Negative coefficients are permitted by (6).

After a higher smooth target resolution, take the crepant transform of $\Lambda$ and pull back $C$. The same formula (1) holds on a higher common source resolution, with new effective excess. Hence (6) and (8) remain valid. One may make the relevant supports simple normal crossing while retaining this exact sub-pair, rather than changing it to an unrelated boundary.

## The effective marked-pair MMP

Assume (4) and the branch-marking hypothesis of Theorem A. The pair is now an ordinary effective $1/d$-lc pair. Equations (3) and $\kappa(C)=0$ give a good minimal model

$$
(Q,\Lambda)\dashrightarrow(Q_0,\Lambda_0)
$$

by the accepted ordinary effective-pair minimal-model and abundance inputs used in the preceding note. The program consists of divisorial contractions and flips and extracts no prime divisor.

Let $C_0$ be the pushforward of $C$. Semiampleness and Kodaira dimension zero give $K_{Q_0}+\Lambda_0\sim_{\mathbf Q}0$. Pushing (3) also gives $K_{Q_0}+\Lambda_0\sim_{\mathbf Q}C_0$. Since $C_0$ is effective, it is zero. Thus

$$
\boxed{C_0=0,\qquad d(K_{Q_0}+\Lambda_0)\sim0.}
\tag{9}
$$

The pair remains $1/d$-lc, its retained positive coefficients are at least $1/d$, and $Q_0$ is rationally connected.

Normalize $Q_0$ in $F$ and in its normal closure $L$, and denote the averaged intermediate branch boundary by $\Delta_0$ and the full Galois branch boundary by $\Theta_0$. Since the target program extracts no divisors, ramification data at retained primes are unchanged. The two branch supports are equal: if every intermediate ramification index is one, inertia acts trivially on the faithful coset action defining the normal closure, hence is trivial.

A retained branch prime lies outside $C$ by (9), so the marking hypothesis makes its coefficient in $\Lambda_0$ positive. Conversely $0\le\Lambda_0\le\Delta_0$, so no unbranched prime is marked. Therefore

$$
\boxed{
\operatorname{Supp}\Lambda_0
=\operatorname{Supp}\Delta_0
=\operatorname{Supp}\Theta_0,
\qquad
0\le\Theta_0-\Lambda_0
\le(\operatorname{Supp}\Lambda_0)_{\mathrm{red}}.
}
\tag{10}
$$

This is why effectivity alone is insufficient. A surviving branch prime with coefficient zero in $\Lambda_0$ would be omitted from the marked pair.

## Bounded normal-closure volume with retained excess

First suppose $\Lambda_0>0$. The cited log-Calabi–Yau boundedness theorem supplies a bounded marked projective model $(Q',B')$, isomorphic to $(Q_0,\operatorname{Supp}\Lambda_0)$ in codimension one. Choose a uniformly bounded ample Cartier divisor $J$ such that $J-B'$ is effective. Such a choice follows from a common sufficiently large twist generating the support ideals in the bounded family.

Let $Y'\to Q'$ be the finite normalization in $L$, of degree $g=[L:R]$, and let $\Theta'$ and $\Lambda'$ be the transported boundaries. Codimension-one ramification and (9) give, as rational Weil divisor classes,

$$
K_{Y'}\sim_{\mathbf Q}\pi^*(\Theta'-\Lambda'),
\qquad
0\le\Theta'-\Lambda'\le B'.
\tag{11}
$$

Consequently a fixed divisible multiple of $K_{Y'}$ is bounded above by the same multiple of $\pi^*J$. Pluricanonical sections on any smooth model of $L$ inject into the corresponding reflexive pluricanonical space on normal $Y'$. Thus

$$
\operatorname{vol}(L)\le gJ^3,
\qquad
\boxed{\frac{\operatorname{vol}(L)}{[L:F]}\le dJ^3.}
\tag{12}
$$

No canonical-singularity assertion about $Y'$ is needed for this upper bound. The comparison is with reflexive canonical sections on a chosen normal model, in the correct direction. If $L$ is of general type, the established normalized-volume theorem bounds the original Calabi–Yau source. If it is not of general type, the established nongeneral-type normal-closure theorem gives the bound.

If $\Lambda_0=0$, (10) says that the full cover is unramified in codimension one. Equation (9) then makes the canonical divisor of its finite normalization rationally torsion. Its reflexive pluricanonical spaces in divisible degrees have dimension one. A smooth model of $L$ has a nonzero pulled-back source volume form, so its Kodaira dimension is exactly zero. The existing nongeneral-type normal-closure theorem applies. This zero-branch argument is distinct from any claim that a pulled-back canonical line bundle forces uniform ramification.

Theorem A follows. Unlike the previous vanishing-excess theorem, this argument does not need all prime divisors of the intermediate normalization to be represented on $X$. Complete marking pays for the surviving extraction through the bounded full branch support.

## Cubic source branch and the existing trace restriction

Now let $d=3$, $G=\operatorname{Gal}(L/R)=S_3$, and $H=\operatorname{Gal}(L/F)$ have order two. Let $P\subset X$ be a prime branched in $L/F$, and let $u$ be its normalized restriction to $R$.

The full cyclic inertia over $u$ must be a transposition. Its action on the three cubic embeddings has cycle type $(2,1)$. The source prime $P$ is the unramified cubic sheet; the ramified sheet has index two. Both residue degrees are one.

Since $P$ is represented on smooth $X$,

$$
A_X(P)=1.
$$

Moreover $u(C)=0$: otherwise the effective pullback $q^*C$, which is entirely exceptional over $X$, would have positive coefficient at $P$. Thus the coefficient of $\Lambda$ at $u$ equals the corresponding coefficient of the original norm sub-boundary.

The established cubic trace theorem gives, with $A_u,A_r$ the unramified and ramified source log discrepancies,

$$
A_r\le2A_u.
\tag{13}
$$

Here $A_u=1$, so $A_r=1$ or $2$. Formula (8) becomes

$$
\boxed{
\lambda_u=1-\frac{1+A_r}{3}
\in\left\{\frac13,0\right\},
\qquad
A_{Q,\Lambda}(u)\in\left\{\frac23,1\right\}.
}
\tag{14}
$$

When $A_r=2$, that companion valuation is the ordinary blowup of a source curve: an exceptional valuation of log discrepancy two over a smooth threefold cannot have a point centre or arise later over the generic point of a curve. Its exceptional divisor is birational to a ruled surface. Since both residue degrees are one, its residue field equals that of $P$. Hence $P$ is birationally ruled.

This conclusion does not assert normality of $P$, control of its conductor, or a regular contraction of $P$. Those properties are not consequences of equality of residue fields.

For clarity, the trace calculation retains its rational multiplier. The conjugate top forms satisfy $\Omega_1+\Omega_2+\Omega_3=0$ because their trace is regular on the smooth rationally connected target and therefore zero. At the transposition valuation their orders are $2A_u-1,A_r-1,A_r-1$. A unique minimum is impossible, giving (13). Writing a source form as $v\,p^*\eta$ still has $v\in F^*$; no membership $v\in R^*$ is inferred.

## The explicit finite preparation before full branch resolution

Suppose $\operatorname{Supp}\Lambda$ is simple normal crossing and that $u$ in (14) is exceptional over $Q$. Apply the existing monomial-retraction argument to the smooth sub-pair. The positive coefficients of $\Lambda$ are $1/3$ or $2/3$, while negative and zero components cannot occur in the centre of an exceptional valuation with discrepancy at most one. The primitive positive weights satisfy

$$
\sum_i w_i(1-\lambda_i)\le1.
\tag{15}
$$

There are exactly the following possibilities:

| Boundary coefficients at the stratum | Primitive weights | Coefficient on the extracted divisor |
| --- | --- | --- |
| $(1/3,2/3)$ | $(1,1)$ | $0$ |
| $(2/3,2/3)$ | $(1,1)$ | $1/3$ |
| $(2/3,2/3)$ | $(1,2)$ or $(2,1)$ | $0$ |
| $(2/3,2/3,2/3)$ | $(1,1,1)$ | $0$ |

For a fixed actual boundary this is a finite list. The weighted curve extractions can be realized by two ordinary blowups of the relevant strata; the triple case is an ordinary point blowup. The number of strata is not bounded by this argument.

This is a new application of the previously proved monomial-list mechanism to **source branch** valuations, using (14). No assertion is made that every listed candidate actually occurs.

## Full branch resolution removes the hidden cubic branch

One can do better by making the full branch support $B$ simple normal crossing simultaneously with $\operatorname{Supp}\Lambda$. This is an actual projective birational operation on the target: take an embedded log resolution and normalize the unchanged fields afterward. The new full branch support is contained in the normal-crossing total transform. Its support agrees with that of the intermediate cubic branch, as used in (10).

Assume for contradiction that a source branch valuation is still exceptional over this prepared target. It appears in the table above. Every row involves a component with $\lambda=2/3$. Since $\lambda\le\Delta$ and the cubic ramification possibilities have averaged coefficients $0,1/3,2/3$, that component necessarily has full inertia $C_3$.

At a normal-crossing branch stratum, the local tame inertia generators commute. Equivalently, the relevant stabilizer of the finite Galois normalization is abelian. An abelian subgroup of $S_3$ containing a three-cycle is contained in its centralizer $C_3$. The inertia of a monomial valuation centred in this stratum is consequently trivial or has order three. It cannot be a transposition.

But a source branch valuation in $L/F$ requires transposition inertia, as proved above. This contradiction shows that no such valuation remains exceptional over the prepared target. Zero-coefficient branch components must be included in the normal-crossing divisor; (15) shows that they cannot create an omitted exceptional case.

This proves Theorem B. It makes the actual source branch divisorial on a selected smooth target without assuming the rational map from all of $X$ is a morphism. Other source primes and other extraction valuations can still be contracted. The operation does not keep the target inside the bounded projective presentation of `rc-canonical-surface.md`, because the branch support and the required log resolution are not yet uniformly controlled.

Effectivity of a sub-boundary need not survive a higher crepant resolution. Thus this preparation does not automatically preserve or produce the same-model hypotheses of Theorem A.

The ordinary zero-coefficient branch divisors already present on this prepared model remain. They are precisely the curve-blowup pairings in (14) when they carry source branch. The preparation neither gives them positive $\Lambda$-coefficients nor contracts them.

## Compatibility with the actual cubic fixed-divisor calculation

The fixed divisor used in [elliptic-canonical-cover-constraint.md](elliptic-canonical-cover-constraint.md) is the same generic fixed part as in (1), after passing to a common diagram. Indeed, on a general pencil fibre $S\subset W$ and its smooth target fibre $T\subset Q$,

$$
K_S=K_W|_S
\sim h^*(C|_T)+Z|_S.
$$

The original construction gives $C|_T=L|_T=H_T$, the actual image hyperplane class. The residue formula identifies the complete canonical section space with $s_{Z|_S}h^*H^0(T,H_T)$. Thus the divisor called $Z$ in that surface calculation is exactly $Z|_S$ here, up to the common resolution.

If $q_*Z=0$, every horizontal component of $Z$ maps to a curve dominating the pencil base, so its intersection with a general source fibre maps to a point; vertical components miss the general fibre. Hence

$$
q_*Z=0\quad\Longrightarrow\quad h_*(Z|_S)=0.
\tag{16}
$$

The surface calculation instead proves $h_*(Z|_S)=2B_T+P_T\ne0$ for the properly elliptic cubic image. Its final section also excludes zero in the actual nonruled geometric-genus-zero sector with $p_g\ge30$: $P_T=0$ would imply $H_T^2\le K_T^2-8$, while $H_T^2\ge28$ and $K_T^2\le9$. Therefore

$$
\boxed{q_*Z\ne0}
\tag{17}
$$

in these actual cubic sectors. This does not invalidate the preceding conditional theorem; it shows that its zero-excess hypothesis is unavailable here. The marked-boundary theorem above is a different condition which explicitly allows this required nonzero fixed divisor. Its hypotheses still need production.

## Remaining production gate

On a normal-crossing model, replacing $\Lambda$ by its positive part does produce an effective uniformly klt boundary, but changes the adjoint to

$$
K_Q+\Lambda^+\sim_{\mathbf Q}C+\Lambda^-.
\tag{18}
$$

The Kodaira dimension of this sum is not controlled by rigidity of $C$, and an ordinary zero-coefficient branch component remains unmarked even if all negative coefficients are removed. Thus neither dropping the negative part nor the actual cubic branch preparation proves the hypotheses of Theorem A.

The precise surviving tasks are to produce effectivity of the relevant residual boundary, remove its negative support by an operation preserving sufficient covering data, or mark and control the remaining zero-coefficient branch divisors. The cubic preparation rules out hidden source branch over target strata, but leaves the number, degree, and source-conductor geometry of the visible zero components unbounded.

No uniform branch-degree upper bound or universal replacement pair has been obtained. The substantive outputs are the marked-pair boundedness theorem permitting nonzero excess, the actual cubic branch preparation, and the compatibility obstruction (17). The unrestricted Hodge-bound proposition remains unresolved.
