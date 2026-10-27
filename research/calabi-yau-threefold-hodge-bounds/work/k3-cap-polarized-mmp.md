# Polarized Mori reduction of a K3 cap

Date: 2026-10-27. Status: derived endpoint and joint-path identities, with the root contribution retained. The construction uses the actual ample polarization and the ordinary threefold MMP with scaling. It yields effective correction divisors; those divisors need not be nef on a K3 surface. No uniform bound for the full rigid-cap path is asserted.

## Endpoint statement

Let $V$ be a smooth projective complex threefold with a smooth anticanonical K3 surface $S$, and let $P$ be an ample rational divisor. Put

$$
S\sim-K_V,\qquad N=S|_S,\qquad H=P|_S.
\tag{KPM1}
$$

An ordinary $K_V$-MMP with scaling of $P$ gives terminal $\mathbb Q$-factorial threefolds

$$
V=V_0\dashrightarrow V_1\dashrightarrow\cdots\dashrightarrow V_r=W
\xrightarrow{\,f\,} Z,
\tag{KPM2}
$$

where $f$ is a Mori fiber contraction. Every strict boundary $S_i$ is a Du Val K3 surface. Its minimal resolution is the original abstract K3 surface $S$; write $\mu_i:S\to S_i$ for this contraction of a possibly empty ADE configuration.

Set

$$
n_i=\mu_i^*(S_i|_{S_i}),\qquad
h_i=\mu_i^*(P_i|_{S_i}),
\qquad n=n_r,
\tag{KPM3}
$$

as rational divisor classes on $S$. Here $P_i$ is the pushforward or strict transform of $P$. The restrictions in (KPM3) are defined by taking a Cartier multiple of the ambient divisor.

There are effective rational divisors $\Gamma_i$ on $S$, positive rational numbers $\tau_i,t$, and a nef rational class $B$ on $S$ such that

$$
\begin{gathered}
0<\tau_1\le\cdots\le\tau_r\le t,\\
D=\sum_{i=1}^{r}\Gamma_i,\qquad
E=\sum_{i=1}^{r}\tau_i\Gamma_i,\qquad
0\le E\le tD,\\
\boxed{N\equiv n-D,\qquad H\equiv tn+B-E.}
\end{gathered}
\tag{KPM4}
$$

The inequalities between the displayed effective divisors hold coefficient by coefficient. In particular,

$$
\boxed{\frac{H}{t}\equiv
N+\frac Bt+\sum_i\left(1-\frac{\tau_i}{t}\right)\Gamma_i.}
\tag{KPM5}
$$

The class $B$ is the pullback to $S$ of a nef class on the final Mori base $Z$. If $\dim Z=0$, then $B=0$ and $n$ is nef and big. No assumption about bigness, effectiveness, or the square of the original normal $N$ is needed for (KPM4).

## Boundary through the MMP

Choose a rational volume form on $V$ whose divisor is $-S$. Every step of the ordinary MMP contracts divisors or is an isomorphism in codimension one, so the form has divisor $-S_i$ on each model where the boundary survives. Thus $K_{V_i}+S_i\sim0$, and all these log pairs are crepant.

The ordinary MMP preserves terminal ambient singularities. It cannot contract the boundary itself: if $S_i$ disappeared, the same volume form would give discrepancy $-1$ for its valuation over the next ambient model, contradicting terminality. The smooth initial pair $(V,S)$ is plt and has nonnegative exceptional discrepancies. Crepancy therefore keeps $(V_i,S_i)$ plt, so $S_i$ is normal. Adjunction gives

$$
K_{S_i}+\operatorname{Diff}_{S_i}(0)\sim_{\mathbb Q}0,
\qquad \operatorname{Diff}_{S_i}(0)\ge0.
\tag{KPM6}
$$

Here is a direct way to identify the boundary singularities. Resolve the birational correspondence between $S$ and $S_i$ by a smooth surface $T$:

$$
S\xleftarrow{\ p\ }T\xrightarrow{\ q\ }S_i.
\tag{KPM7}
$$

A nonvanishing two-form on the smooth K3 $S$ pulls back to a form whose canonical divisor on $T$ is the effective exceptional divisor of $p$. Pushing this divisor forward by $q$ gives an effective representative of $K_{S_i}$. Equation (KPM6) makes its sum with the effective different $\mathbb Q$-linearly trivial. Both effective divisors must therefore be zero. The discrepancy divisor on $T$ is then effective, proving that $S_i$ is canonical. Canonical surface singularities are Du Val, and their crepant minimal resolution is a smooth K3. Uniqueness of the smooth minimal model identifies that resolution with $S$.

In particular,

$$
K_{S_i}\sim0,\qquad \operatorname{Diff}_{S_i}(0)=0,
\qquad S\xrightarrow{\mu_i}S_i.
\tag{KPM8}
$$

The exceptional curves of each individual $\mu_i$ form a negative definite ADE configuration, of rank at most $\rho(S)-1\le19$. This does not bound the union of root curves encountered at different steps, or repetitions of a root as a boundary blowup center.

For the MMP singularity comparison used here and below, see [Kollár et al., *Flips and abundance*, Proposition 2.28 and Remark 2.28.3, p. 42](https://numdam.org/item/AST_1992__211__1_0.pdf). The same volume-form argument proves the stated log crepancy without imposing smoothness on the later ambient models.

## Scaling parameter

Run the ordinary $K$-MMP with scaling of the numerical class of $P$, after multiplying it initially if necessary so that the initial nef wall is defined. At the $i$th selected ray, the supporting class can be written

$$
K_{V_{i-1}}+\lambda_iP_{i-1},
\qquad
0<\lambda_r\le\cdots\le\lambda_1.
\tag{KPM9}
$$

The reciprocal parameter is $\tau_i=\lambda_i^{-1}$. This is equivalent to using the nef wall

$$
P_{i-1}-\tau_iS_{i-1}.
\tag{KPM10}
$$

Existence of an attained rational scaling wall is [Keel–Matsuki–McKernan, Lemma 2.2 and Remark 2.3](https://mathweb.ucsd.edu/~jmckerna/Papers/abu.pdf). Existence and termination of the threefold flips are recorded in [Kollár et al., Proposition 6.15, p. 86](https://numdam.org/item/AST_1992__211__1_0.pdf). Divisorial steps decrease Picard number, so the process is finite.

There is no minimal-model outcome: the boundary persists and is nonzero effective, so $K_{V_i}\sim-S_i$ has negative intersection with the square of any ample divisor and cannot be nef. The process ends with the Mori fiber contraction in (KPM2). Let $t$ be the reciprocal of its final scaling parameter. Monotonicity gives the first line of (KPM4).

The pushforward $P_i$ need not be ample after a flip. The argument uses the supporting nef wall supplied by scaling; it does not restart an ample-threshold argument on each transformed $P_i$.

The final nef class is numerically pulled back from the Mori base:

$$
P_W-tS_W\equiv f^*L,\qquad L\ \text{nef on }Z.
\tag{KPM11}
$$

Indeed, it is trivial on the unique relative extremal ray; the relative Picard-number-one property identifies it with a base class. Nefness descends along the surjective morphism. Restriction and pullback by $\mu_r$ give

$$
h_r\equiv tn+B,\qquad
B=\mu_r^*(f|_{S_W})^*L\ \text{nef}.
\tag{KPM12}
$$

## Effective boundary increment

Consider one birational step, with a common smooth resolution

$$
V_{i-1}\xleftarrow{\ p\ }U\xrightarrow{\ q\ }V_i.
\tag{KPM13}
$$

Ordinary MMP negativity gives an effective rational divisor

$$
F_i=p^*K_{V_{i-1}}-q^*K_{V_i}\ge0.
\tag{KPM14}
$$

Resolve further so that the strict transform $\widetilde S$ is smooth. Since the boundary is not contracted, it is not a component of $F_i$. Consequently $F_i|_{\widetilde S}$ is effective. The two boundary maps factor through the fixed minimal K3 $S$; let $a:\widetilde S\to S$ be the resulting birational morphism. Define

$$
\Gamma_i=a_*(F_i|_{\widetilde S})\ge0.
\tag{KPM15}
$$

Restricting (KPM14) to $\widetilde S$ and pushing forward gives

$$
n_i-n_{i-1}\equiv\Gamma_i.
\tag{KPM16}
$$

At the selected wall, the two transforms of (KPM10) have the same numerical pullback to $U$. For a divisorial contraction this is descent of the supporting divisor; for a flip both wall divisors descend over the common contraction. Hence

$$
p^*P_{i-1}-q^*P_i=-\tau_iF_i.
\tag{KPM17}
$$

Restriction and pushforward give

$$
h_i-h_{i-1}\equiv\tau_i\Gamma_i.
\tag{KPM18}
$$

Summing (KPM16) and (KPM18), and then applying (KPM12), proves (KPM4).

For an ordinary blowdown of a smooth boundary curve $C$ with unchanged boundary, $\Gamma_i=C$. Formula (KPM15) also retains the contributions from point contractions and flips, which can involve rational root cycles on the minimal K3. The proof requires no global factorization into smooth boundary-curve blowdowns.

## Joint path cancellation

Now suppose two such caps are the endpoints of a projective normally matched K3 path, and $P$ comes from a global ample rational divisor. Identify all minimal boundary K3 surfaces through the path. Apply (KPM4) separately at the two endpoints:

$$
N_\pm=n_\pm-D_\pm,\qquad
H_\pm=t_\pm n_\pm+B_\pm-E_\pm,\qquad
0\le E_\pm\le t_\pm D_\pm.
\tag{KPM19}
$$

The [K3 link transport theorem](k3-link-polarization-transport.md) supplies an effective integral total link defect $F$, a nonnegative number $L$ equal to the sum of the actual ruling degrees, and an effective rational divisor $Z_{\mathrm{pol}}$ satisfying

$$
N_-+N_+=F,\qquad
H_+=H_-+LN_--Z_{\mathrm{pol}},
\qquad
0\le Z_{\mathrm{pol}}\le LF.
\tag{KPM20}
$$

The zero-link convention is $L=F=Z_{\mathrm{pol}}=0$. Put

$$
\Theta=t_-+t_++L>0,\qquad
n_-+n_+=D_-+D_++F.
\tag{KPM21}
$$

Substituting (KPM19) into (KPM20) gives the two simultaneous identities

$$
\begin{aligned}
\Theta n_-+B_--B_+
&\equiv(t_++L)D_-+E_-
 +(t_+D_+-E_+)+t_+F+Z_{\mathrm{pol}},\\
\Theta n_++B_+-B_-
&\equiv(t_-+L)D_++E_+
 +(t_-D_--E_-)+(t_-+L)F-Z_{\mathrm{pol}}.
\end{aligned}
\tag{KPM22}
$$

Every term on the right is effective. In the second line, the final expression is $t_-F+(LF-Z_{\mathrm{pol}})$. Thus both terminal combinations have effective representatives, with all coefficients tied to the actual global polarization and actual scaling walls. The endpoint polarizations have not been replaced by a common class.

An irreducible curve on a smooth K3 has square at least $-2$. Those of nonnegative square are nef; a negative curve is a smooth rational $(-2)$-curve. Split every displayed effective divisor into these two parts. Then (KPM22) is a sum of a nef part and an explicit effective root part. The entire right side need not be nef, and its square need not be nonnegative. Pairing either identity with any nef test class remains valid. Erasing the root part, or treating its multiplicity as bounded by the ADE rank of one intermediate contraction, is not justified.

## Degree bound away from the root part

There is a useful consequence at an endpoint with $B=0$, $n$ nef and big, and

$$
N\cdot H\ge0.
\tag{KPM23}
$$

In particular, these terminal hypotheses hold for a Mori contraction to a point. Let $D_{\ge0}$ be the sum, with multiplicity, of those irreducible components of the effective representative $D$ in (KPM4) whose square is nonnegative. Then

$$
\boxed{n\cdot D_{\ge0}<2n^2.}
\tag{KPM24}
$$

To prove this, set $h=H/t$, $e=E/t$, and $M=D-e$. These are chosen effective representatives for $e,M$, and

$$
h=n-e,\qquad N=h-M,\qquad
M\cdot h\le h^2,\qquad n\cdot h\le n^2.
\tag{KPM25}
$$

The last inequality follows from nefness of $n$ and effectivity of $e$. Write $M_{\ge0}$ and $e_{\ge0}$ for their parts supported on curves of nonnegative square. They are nef, and $M_{\ge0}\cdot h\le h^2$.

Lorentz linear algebra in $N^1(S)_{\mathbb R}$ gives, for a nef class $J$ with $J\cdot h\le h^2$,

$$
n\cdot J\le
n\cdot h+\sqrt{(n\cdot h)^2-n^2h^2}.
\tag{KPM26}
$$

Indeed, decompose $n,J$ into their components parallel and orthogonal to the positive vector $h$. The orthogonal form is negative definite, and $J^2\ge0$ bounds the norm of its orthogonal component. Cauchy–Schwarz gives (KPM26). Also

$$
n\cdot e_{\ge0}\le n\cdot e=n^2-n\cdot h.
$$

Add these inequalities for $J=M_{\ge0}$. Since $D_{\ge0}=M_{\ge0}+e_{\ge0}$ and $h^2>0$, the result is

$$
n\cdot D_{\ge0}
\le n^2+\sqrt{(n\cdot h)^2-n^2h^2}
<n^2+n\cdot h\le2n^2.
$$

This bounds the unweighted non-root degree in the terminal nef class. It does not bound the root multiplicities, nor does this note infer an integral degree bound from a rational terminal class. The [repeated-root cap](positive-degree-rigid-k3-cap.md) is consistent with this distinction. The [Pell cap family](k3-cap-lorentz-polarization-obstruction.md) has negative degree of its normal against every actual ample restriction and does not satisfy (KPM23).

## Nef class at a del Pezzo terminal model

Suppose the final Mori base has dimension one. It is $\mathbb P^1$: the anticanonical boundary meets a general smooth del Pezzo fiber in a connected genus-one curve, and a K3 cannot map onto a positive-genus curve. Let $C$ be the pullback to $S$ of a fiber of $S_W\to\mathbb P^1$. It is a nonzero integral nef class, and

$$
C^2=0,\qquad
d=n\cdot C=K_{F_{\mathrm{gen}}}^2\in\{1,\ldots,9\}.
\tag{KPM27}
$$

Define rational classes and a rational number

$$
\nu=-\frac{n^2}{2d},\qquad
Q=\frac{n+\nu C}{d}.
\tag{KPM28}
$$

Then $Q^2=0$ and $Q\cdot C=1$. The class $Q$ lies on the boundary of the positive cone containing $C$, but it need not be nef. Nevertheless,

$$
\boxed{Q+C\text{ is nef and big},\quad (Q+C)^2=2,}
\tag{KPM29}
$$

or equivalently

$$
n+(\nu+d)C=d(Q+C)\text{ is nef and big},\qquad
\bigl(n+(\nu+d)C\bigr)^2=2d^2\le162.
\tag{KPM30}
$$

Here is the root calculation. Let $R$ be an irreducible $(-2)$-curve with $m=C\cdot R>0$. Since $C$ is integral, $m\ge1$. Decompose

$$
R=mQ+(Q\cdot R)C+v,\qquad
v\perp Q,C.
$$

The plane spanned by $Q,C$ is hyperbolic, so $v^2\le0$. Hence

$$
-2=2m(Q\cdot R)+v^2,\qquad
Q\cdot R\ge-\frac1m,\qquad
(Q+C)\cdot R\ge m-\frac1m\ge0.
\tag{KPM31}
$$

If $C\cdot R=0$, then $R$ is vertical. When $\mu_r$ contracts $R$, one has $n\cdot R=0$; otherwise its image is a curve in a Mori fiber, so relative ampleness of $-K_W$ gives $n\cdot R>0$. Therefore $Q\cdot R=(n\cdot R)/d\ge0$ in the vertical case as well.

Finally, every irreducible curve of nonnegative square lies in the closed positive cone and has nonnegative intersection with $Q+C$. This proves nefness; its square is two, proving bigness.

The coefficient $\nu+d$ may be negative. Equations (KPM29)–(KPM30) assert nefness on the minimal boundary K3, and do not assert that the corresponding divisor is nef on the ambient threefold. All classes are retained as rational classes. No bound for a Cartier index or a denominator is used.

## Remaining constraint

Equations (KPM19)–(KPM22) are necessary constraints on both endpoints of the same projective path, including their actual polarization and the full effective internal defect. They extend the [abelian polarized reduction](rational-abelian-cap-polarized-mmp.md) without importing the abelian assertion that every effective divisor is nef.

The root multiplicities in these identities remain the essential unresolved contribution. The square-two class in (KPM29) controls the root walls of a del Pezzo terminal normal, while (KPM24) controls the non-root part at a positive-degree Fano terminal endpoint. Neither statement alone bounds the entire defect of an arbitrary K3 path, the number of rational boundary blowups, or the Hodge numbers of all smoothings.

