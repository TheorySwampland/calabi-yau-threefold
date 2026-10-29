# Cubic cycle removal from polar discrepancy and normal jets

Date: 2026-10-28. Active baseline: `8620a6a`. Status: a new weighted section-ring removal, actual effective-pair MMP contraction, and two source Hodge-bounded sectors; proofs below await separate mathematical review. The complete source traces, including represented primes over higher target centres, are retained. No universal bound for every surviving cycle is asserted.

## Result

Keep the actual prepared non-Galois cubic field $R\subset F=\mathbf C(X)$ of [horizontal-sheet-production.md](horizontal-sheet-production.md). Its notation is

$$
K_W^{\Omega}=q^*C+Z,\qquad
\Lambda=\Delta-\frac13q_*Z,\qquad
\Gamma=\Lambda-C,
\qquad K_Q+\Lambda\sim_{\mathbf Q}C.
\tag{1}
$$

The smooth target $Q$ is rationally connected, the full support is simple normal crossing, and the trace has been divided by its entire divisorial common factor. Write

$$
N=\Lambda^-=N_{\mathrm{in}}+N_{\mathrm{out}},\qquad
\widehat C=C+N_{\mathrm{in}},\qquad
N_{\mathrm{out}}=\sum_{i\in I}n_iD_i.
\tag{2}
$$

For the distinguished exceptional degree-one sheet of $D_i$, let $v_i$ be its source valuation and let $Z_i$ be its centre on the original smooth $X$. Retain the full effective source divisor

$$
T_i=\pi_*q^*D_i,
\qquad
T=\sum_{i\in I}n_iT_i=\pi_*q^*N.
\tag{3}
$$

The last equality uses the complete exceptional pullback of the internal part. The coefficients of $T_i$ at every represented source prime are kept, even if that prime has a curve or point centre on $Q$.

Let

$$
u=\frac{(\Omega_2-\Omega_3)^2}{\Omega_1^2}\in F,
\qquad
P_\infty=(u)_\infty,
\qquad P_1=(u-1)_0
\tag{4}
$$

be the actual source orbit function and its two indicated divisors. Then $P_\infty$ is reduced, $P_1\sim P_\infty$, and the new global trace bound is

$$
\boxed{3T\le P_1.}
\tag{5}
$$

It is a divisor inequality on $X$, not a calculation using only generic normalization sheets.

**Theorem A: weighted removal.** Put $a_{ij}=v_i(T_j)$. At any selected vertex whose distinguished valuation is the ordinary blowup of a smooth source curve $C_i$, choose $\mu_i>0$ for which every effective Cartier divisor $G$ on $X$ satisfies

$$
\mu_i\operatorname{mult}_{C_i}G+G\cdot C_i\ge0.
\tag{6}
$$

Such a number exists for every smooth $C_i$. Define

$$
M_{ij}=
\begin{cases}
a_{ij}+(T_j\cdot C_i)/\mu_i,&\text{at a selected ordinary curve row},\\
a_{ij},&\text{at an unmodified row}.
\end{cases}
\tag{7}
$$

All entries are nonnegative. Every actual external pole vector $p$ of a rational section of $m(C+N)$ satisfies

$$
\boxed{p\le Mp.}
\tag{8}
$$

A sink strongly connected component $J$ with $\rho(M_{JJ})<1$ consequently has no poles and can be removed. Iterate this operation on the retained principal submatrix. Every deleted negative divisor is fixed in the actual adjoint section ring and is contracted by the ordinary good MMP of $(Q,\Lambda^+)$. If all vertices are deleted, that program produces the actual effective norm endpoint

$$
\boxed{
\Gamma_0\ge0,\qquad
(Q_0,\Gamma_0)\text{ is }1/3\text{-lc},\qquad
3(K_{Q_0}+\Gamma_0)\sim0.
}
\tag{9}
$$

In particular $\rho(M)<1$ suffices. A convenient certificate is a vector $w_i>0$ with $Mw<w$. The fractional entries in (7) can remove a directed cycle that the unweighted source-incidence test could not remove.

For a smooth rational centre,

$$
N_{C_i/X}=\mathcal O(a_i)\oplus\mathcal O(-2-a_i),
\qquad
\boxed{\mu_i=\max\{-a_i,a_i+2\}}
\tag{10}
$$

is an explicit choice. A projective source flop is not needed for the section-ring operation.

**Theorem B: strict polar discrepancy.** Suppose every exceptional divisorial valuation $v$ over $X$ satisfies

$$
\boxed{v(P_\infty)<3\bigl(A_X(v)-1\bigr).}
\tag{11}
$$

Then the original incidence graph is acyclic, (9) is produced, and every reverse zero orientation B is absent. The sources in this sector have uniformly bounded Hodge numbers and their normal-closure canonical volumes have a uniform upper bound.

Condition (11) is the exceptional-discrepancy condition for the pair $(X,P_\infty/3)$ to be terminal. The displayed inequality specifies the convention being used. In particular,

$$
(X,\tfrac23P_\infty)\text{ klt}
\tag{12}
$$

is sufficient.

**Theorem C: negative triple-curve degree.** Suppose $(X,2P_\infty/3)$ is log canonical. Suppose every irreducible curve $C'$ of generic multiplicity three in $P_\infty$ is smooth and satisfies

$$
\boxed{P_\infty\cdot C'<0.}
\tag{13}
$$

Then the normal-jet operation produces (9), reverse orientation B is absent, and the same uniform Hodge and normal-closure volume bounds hold. The curves may have arbitrary genera and may meet one another. No uniform bound for the auxiliary $\mu_i$ is needed.

Both source criteria concern the moving polar divisor $P_\infty$. The full reduced branch divisor of the quadratic normal closure can have additional components cancelled from this pole divisor. No half-branch klt hypothesis on that full divisor is imposed here.

## Input and boundary convention

The regular orbit morphism and exact special-fibre identity are accepted from [mixed-sheet-repair.md](mixed-sheet-repair.md). The source pole-set argument, full trace convention, and MMP contraction of an asymptotic fixed negative divisor are accepted from [horizontal-sheet-production.md](horizontal-sheet-production.md). They are used without another proof audit.

The standard conormal-algebra input in the new jet argument is the regular-immersion identity

$$
\mathcal I_{C'}^r/\mathcal I_{C'}^{r+1}
\simeq\operatorname{Sym}^rN_{C'/X}^*;
$$

see [Stacks Project, Lemmas 31.22.5 and 31.22.12](https://stacks.math.columbia.edu/tag/0638). The matrix and polar calculations below are derived directly.

For the Hodge consequence, [effective-boundary-production.md](effective-boundary-production.md) supplies the canonical comparison when an actual effective norm model exists and reverse orientation B is absent. Its normalized-cover-volume consequence and the complementary nongeneral-type branch are the accepted [volume theorem](normal-closure-volume.md) and [non-general-type theorem](non-general-type-normal-closure.md). No canonicality assertion for the finite normalization is inserted.

## The polar divisor and the complete trace bound

The normal quadratic cover of the original source has reduced branch $B=(b=0)$ and line bundle $\mathscr N$, with

$$
y^2=b,\qquad
\Omega_2-\Omega_3=s\,\frac{\Omega_1}{y},
\qquad s\in H^0(X,\mathscr N),
\qquad u=s^2/b.
\tag{14}
$$

This is the actual global section from [reverse-branch-production.md](reverse-branch-production.md). Along a branch prime, $b$ has order one. It is a simple pole of $u$ exactly when $s$ has order zero there. If $s$ vanishes there, $u$ has positive odd order instead. Outside $B$, $u$ has no divisorial pole. Thus $P_\infty$ is the reduced sum of the branch components not cancelled by $s$.

Since $u$ and $u-1$ have the same polar divisor,

$$
\operatorname{div}(u-1)=P_1-P_\infty.
\tag{15}
$$

The orbit-quotient coordinate used for the special fibre can be written

$$
j=2\frac{(u+3)^3}{(u-1)^2}.
\tag{16}
$$

Its actual polar divisor on $X$ is $P_\infty+2P_1$. Pushing the full pullback of the accepted target identity

$$
F_*=6N+D_0+3D_{\ge1}
$$

to $X$ therefore gives the exact equality

$$
\boxed{
6T+\pi_*q^*D_0+3\pi_*q^*D_{\ge1}
=P_\infty+2P_1.
}
\tag{17}
$$

Every term on the left is effective. The preceding source-base theorem gives $\operatorname{Supp}T\subseteq\operatorname{Supp}P_1$. The zero and polar divisors of $u-1$ share no prime. Comparing (17) on that support proves (5).

This argument keeps the entire Cartier pullback before pushing. In particular it does not drop source primes whose target centre lies in an intersection stratum.

## Source discrepancy measures the incidence deficit

For an external negative prime, the two possible residual profiles give

$$
\begin{array}{c|c|c|c}
\text{profile}&A_X(v_i)&v_i(u)&n_i\\ \hline
(0,0,k),\ k>0&k+1&-2k&k/3\\
(0,k),\ k\ge2&k+1&-(2k+1)&(k-1)/3.
\end{array}
\tag{18}
$$

Consequently both rows satisfy the same identity

$$
\boxed{3n_i=3\bigl(A_X(v_i)-1\bigr)+v_i(u).}
\tag{19}
$$

Since $v_i(u)<0$, one has $v_i(u-1)=v_i(u)$. Applying the valuation to (15) gives

$$
v_i(P_1)=v_i(P_\infty)+v_i(u).
$$

Combining this with (5) and (19) yields

$$
\boxed{
n_i-v_i(T)
\ge A_X(v_i)-1-\frac13v_i(P_\infty).
}
\tag{20}
$$

The left side is $n_i-\sum_j a_{ij}n_j$. Each $a_{ij}$ is a nonnegative integer, positive exactly when the original source-incidence graph has the arrow $D_i\to D_j$.

Under (11), every arrow strictly decreases the negative coefficient:

$$
n_j\le a_{ij}n_j\le v_i(T)<n_i.
\tag{21}
$$

A finite graph with this property has no directed cycle. The accepted acyclic-incidence theorem then produces (9).

For (12), klt gives $v(P_\infty)<3A_X(v)/2$. Every exceptional valuation over a smooth $X$ has $A_X(v)\ge2$, so

$$
\frac32A_X(v)\le3\bigl(A_X(v)-1\bigr).
$$

Thus (12) implies (11).

## A normal jet gives a second pole inequality

Let $C'\subset X$ be a smooth projective curve. Choose a line bundle $L$ of positive degree $\mu$ such that $N_{C'/X}\otimes L$ is generated. Dualizing an evaluation surjection gives an injection

$$
N_{C'/X}^*\hookrightarrow L^{\oplus r_0}.
\tag{22}
$$

Such an $L$ exists after a sufficiently positive twist; its degree need not be bounded uniformly.

Let $G\ge0$ be an effective Cartier divisor, and put $r=\operatorname{mult}_{C'}G$. Its first nonzero normal term is a nonzero section of

$$
\operatorname{Sym}^rN_{C'/X}^*\otimes\mathcal O_{C'}(G).
\tag{23}
$$

The generic order gives a global section here: the earlier normal graded pieces are locally free on the smooth integral curve, so a class vanishing generically vanishes everywhere. The section in (23) may vanish at finitely many points; no smoothness or normality of $G$ is assumed.

Taking symmetric powers of (22) injects (23) into a direct sum of copies of $L^r\otimes\mathcal O_{C'}(G)$. A line bundle with a nonzero section on a projective smooth curve has nonnegative degree. Therefore

$$
\boxed{\mu\operatorname{mult}_{C'}G+G\cdot C'\ge0,}
\tag{24}
$$

which proves the existence assertion in Theorem A.

When $C'\simeq\mathbf P^1$, adjunction gives $\deg N_{C'/X}=-2$. In the splitting (10), the largest degree of a summand of $\operatorname{Sym}^rN^*$ is $r\mu_i$. The same argument proves (24) for the explicit sharp choice in (10).

Now take an actual section $h\in H^0(Q,m(C+N))$, and let

$$
p_j=\max\{0,-\operatorname{ord}_{D_j}h\}.
$$

The complete source-pole comparison gives the effective Cartier divisor

$$
G_h=\operatorname{div}_X(h)+\sum_jp_jT_j\ge0.
\tag{25}
$$

If row $i$ is an ordinary curve-blowup valuation and $p_i>0$, its ramification index one gives $v_i(h)=-p_i$. Thus

$$
\operatorname{mult}_{C_i}G_h
=-p_i+\sum_jp_ja_{ij},
\qquad
G_h\cdot C_i=\sum_jp_j(T_j\cdot C_i).
$$

Applying (24) proves the selected row of (8). If $p_i=0$, that inequality is automatic once the entries are nonnegative. Applying (24) separately to each $T_j$ proves their nonnegativity.

At an unmodified row, effectivity of (25) alone gives $p_i\le\sum_ja_{ij}p_j$ whenever $p_i>0$, and again the zero case is automatic. This proves (8) for every row.

Positive intersections with a trace not containing $C_i$ remain in (7). They can create an additional matrix edge and cannot be silently omitted. All divisor multiplicities and higher-centre trace contributions likewise remain in (25).

## A cyclic block can be removed

For a nonnegative matrix with spectral radius less than one, its powers tend to zero. Hence a nonnegative vector satisfying $p\le Mp$ satisfies $p\le M^rp$ for every $r$ and must be zero. Alternatively, if $Mw<w$ for a positive vector $w$, take a positive maximum of $p_i/w_i$; its row contradicts (8).

Apply this first to a sink strongly connected block of the nonzero-entry graph. It has no outgoing matrix coupling to the other retained vertices, so its pole coordinates satisfy the closed block inequality. If its spectral radius is below one they vanish. After deleting it, the same argument applies to any newly exposed sink block. The matrix data are not changed; only its retained principal submatrix is used.

If $I_{\mathrm{ret}}$ is the set left after these removals, the actual rational-section equality is

$$
\boxed{
H^0(Q,m(C+N))
=H^0\!\left(Q,m\left(\widehat C+
\sum_{i\in I_{\mathrm{ret}}}n_iD_i\right)\right)
}
\tag{26}
$$

for sufficiently divisible $m$. Indeed a removed pole coordinate is nonnegative as a target valuation, improving its allowed pole bound to zero; all other prime inequalities are retained.

Each removed $D_i$ is therefore fixed in $|m(C+N)|$ with coefficient at least $mn_i$. The ordinary effective-pair good MMP preserves this adjoint ring. A retained prime on its semiample endpoint cannot have that positive linear fixed order, so every removed prime is contracted. When all vertices are removed, rigidity of $\widehat C$ gives Kodaira dimension zero and the endpoint (9), exactly as in the accepted source-incidence construction.

A concrete cyclic sector illustrates the difference from unweighted removal. Suppose a current sink block is a simple directed cycle with unit valuation weights. At one ordinary smooth rational centre $C_i$, suppose the successor trace has negative intersection with $C_i$ and all other retained traces are disjoint from $C_i$. Its corrected cycle weight is

$$
1+\frac{T_{i+1}\cdot C_i}{\mu_i}\in[0,1),
$$

while the other cycle weights remain one. The block's spectral radius is the appropriate root of the product of its cycle weights, hence is less than one. The entire cycle contracts through the proved section-ring operation. This is a source-geometric sufficient condition; it does not assert that every trace or cycle has that intersection pattern.

## The log-canonical polar boundary leaves only critical curve rows

Assume now $(X,2P_\infty/3)$ is log canonical. For every external negative valuation,

$$
v_i(P_\infty)\le\frac32A_X(v_i).
$$

Equation (20) therefore gives

$$
\boxed{
n_i-v_i(T)\ge\frac12A_X(v_i)-1\ge0.
}
\tag{27}
$$

In particular $An\le n$, with $n=(n_i)$. Along any directed cycle the weights cannot increase, so they are all equal and every row on that cycle must attain equality. Its unique outgoing entry has value one; any other positive entry would violate (27).

Equality in (27) forces

$$
A_X(v_i)=2,\qquad v_i(P_\infty)=3.
$$

Among the external profiles (18), this is exactly the identity case $k=1$, with $n_i=1/3$. The valuation is the ordinary blowup of its source curve. It also satisfies

$$
v_i(u)=-2,\qquad v_i(P_1)=1.
\tag{28}
$$

Thus the non-strict polar situation has a precise remaining possibility: unit-weight cycles through ordinary multiplicity-three polar curves. This statement retains full traces and does not identify their responsible source primes with generic normalization companions.

More generally every row with $(An)_i=n_i$ has this same description, even if it is not on a directed cycle.

## Negative degree makes every critical row strict

Impose the smoothness and degree hypothesis (13). Leave every row with $(An)_i<n_i$ unmodified. At each equality row, the curve $C_i$ is smooth by hypothesis, so choose a normal-jet number $\mu_i>0$ and use (7).

The effective divisor

$$
E=P_1-3T\ge0
$$

has value zero at this ordinary curve valuation: by (28) and equality of the row mass, $v_i(P_1)=1=3v_i(T)$. Therefore $C_i$ is not contained in its support, and $E\cdot C_i\ge0$. Since $P_1\sim P_\infty$,

$$
\boxed{
T\cdot C_i
\le\frac13P_1\cdot C_i
=\frac13P_\infty\cdot C_i<0.
}
\tag{29}
$$

The corrected weighted row consequently satisfies

$$
(Mn)_i=(An)_i+\frac{T\cdot C_i}{\mu_i}<n_i.
$$

All unmodified rows were already strict. Thus $Mn<n$ on the entire finite vertex set. The positive-weight certificate in Theorem A removes every pole and produces (9).

The proof uses neither rationality nor disjointness of the curves. The auxiliary jet bound is finite for each smooth curve, and its size is irrelevant to the strict inequality and the uniform endpoint pair.

## The same polar conditions exclude reverse zero orientation

A reverse orientation-B valuation has source discrepancies $(A_u,A_r)=(2,1)$. Its distinguished source valuation $v$ is the ordinary blowup of a curve, and the three source-form orders on the normal closure are $(3,0,0)$. Therefore

$$
\boxed{A_X(v)=2,\qquad v(u)=-3.}
\tag{30}
$$

Since $v(P_1)\ge0$, equation (15) gives $v(P_\infty)\ge3$. This directly contradicts (11).

Under Theorem C's log-canonical hypothesis, one instead has $v(P_\infty)\le3$. Equality is forced, and $v(P_1)=0$. Its centre is therefore a multiplicity-three polar curve $C'$ which is not contained in $P_1$. Effectivity then gives

$$
P_\infty\cdot C'=P_1\cdot C'\ge0,
$$

contradicting (13). Thus orientation B is absent under either source criterion, on every target representation of the field.

The effective model (9) and this global exclusion now supply exactly the hypotheses of [the canonical comparison theorem](effective-boundary-production.md). Its bounded positive target marking yields a uniform normalized canonical-volume bound, and the accepted cover-volume and nongeneral-type theorems give uniformly bounded source Hodge numbers. This completes Theorems B and C. No separate bound on the full branch degree, the number or genera of cancelled-branch centres, or the normal-jet constants is used.

## When a supplied ordinary flop realizes the row change

There is also a geometric interpretation of the row with $N_{C_i/X}=\mathcal O(-1)^{\oplus2}$. Suppose an actual projective ordinary flop of $C_i$ is supplied. On its common blowup, the exceptional divisor is $E_i\simeq\mathbf P^1\times\mathbf P^1$ with normal bundle $\mathcal O(-1,-1)$.

For a full trace $T_j$, put $a_{ij}=\operatorname{mult}_{C_i}T_j$ and $d_{ij}=T_j\cdot C_i$. Its strict transform on the common blowup restricts to bidegree

$$
(a_{ij}+d_{ij},a_{ij})
$$

on $E_i$. The other blowdown gives the exact formula

$$
\boxed{
\operatorname{mult}_{C_i^+}T_j^+
=a_{ij}+d_{ij}.
}
\tag{31}
$$

A flop identifies all prime divisorial valuations and is crepant. Thus $T_j^+$ is the complete strict transform of $T_j$; higher-target-centre contributions have not disappeared from the formula.

If

$$
T\cdot C_i=-\operatorname{mult}_{C_i}T,
$$

the positive weighted sum of the nonnegative quantities in (31) is zero, so the whole transformed row vanishes. A supplied projective flop sequence through disjoint centres meeting every directed cycle, with the other centres unchanged, therefore makes the graph acyclic. The normal-jet proof already gives fixed-part removal under the same row-zero condition without assuming such a flop exists.

The existence and projectivity of that sequence are not inferred from the normal-bundle calculation alone. Formula (31) is an additional realization when the actual source operation is available.

## Remaining cycle

The new operation can remove spectral subcritical cycles and produces two source-bounded sectors from the moving polar divisor. The general source may fail the polar discrepancy bounds, have singular critical curve centres, or have nonnegative polar degree on them. The full corrected matrix can still contain a sink block with spectral radius at least one.

Such a block does not prove that nonconstant sections exist, nor that $C+N$ is big. It records what the proved valuation and normal-jet inequalities have not eliminated. No universal source flop, field replacement, or upper bound for that remaining spectral data is supplied.

Target blowups are not being used as an Iitaka-dimension decrease. The effective models above come from exact removal of actual source poles followed by the ordinary effective-pair MMP. The unrestricted Hodge-bound proposition remains unresolved.
