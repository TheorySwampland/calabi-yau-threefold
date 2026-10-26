# Rational boundary and a finite canonical divisor program

Date: 2026-10-22. Scope corrected: 2026-10-27. Status: qualitative deduction restored by [the independent big-divisor and boundary-lattice proof](big-divisor-boundary-rationality.md), pending separate review. Rationality, nonvanishing and existence of a finite canonical program require no prime Chern floor. The numerical length bound below retains its floor hypothesis after the [Type III source correction](pseudoeffective-chern-flop-bound.md#the-prime-divisor-chern-floor). The original floor-dependent derivation is preserved in that numerical scope. No universal Hodge bound is asserted.

Continuation: the independent boundary proof also restores the qualitative conclusion of [uniform-sigma-lattice-fan.md](uniform-sigma-lattice-fan.md), which strengthens the common denominator below to discrete coefficient slopes and finite rational Zariski fans on rational polyhedral subcones. Its claimed bound on the number of lower-model steps by $\lfloor Q(c_2(X)+8H^2)h^*D/2\rfloor$ must likewise retain the floor input used to control the negative part. This divisorial fan does not control all small nef chambers.

## Result

Let $Y$ be a projective $\mathbf Q$-factorial canonical threefold with $K_Y\sim0$, and suppose it admits a projective crepant resolution

$$
h:X\longrightarrow Y
$$

with $X$ a smooth strict projective Calabi–Yau threefold. Let $D$ be any rational pseudoeffective divisor on $Y$. No effective representative, movable hypothesis, or initial nef certificate is assumed.

For the numerical bound (4) only, impose the following **floor hypothesis**: on every smooth crepant source occurring in the directed programs considered below, each prime with positive coefficient in the pulled-back negative part, including every prime in an effective repair, has Chern degree at least $-6$. It suffices to assume $c_2(V)E\ge-6$ for every prime on every smooth flop model $V$ of $X$. A sufficient geometric endpoint condition for an individual prime is given in the [corrected floor note](pseudoeffective-chern-flop-bound.md#the-prime-divisor-chern-floor); a generic transverse $A_1$ or $A_2$ label alone does not supply it. Brown–Wemyss's singular-centre example invalidates the old unrestricted classification proof, but does not itself disprove the numerical floor.

**Canonical divisor-program theorem.** By [the independent boundary proof](big-divisor-boundary-rationality.md#result), there exists a finite choice of sequence of primitive projective $D$-negative divisorial contractions and small flops

$$
Y=Y_0\dashrightarrow Y_1\dashrightarrow\cdots\dashrightarrow Y_N
\tag{1}
$$

through $\mathbf Q$-factorial canonical $K$-trivial threefolds, ending with a nef divisor $D_N$. Each model has a smooth projective crepant source $h_i:X_i\to Y_i$, with every $X_i$ obtained from $X$ by smooth flops. Under accepted numerical semiampleness, $D_N$ is semiample. The rational section ring is preserved along (1), and $D$ is rational-linearly equivalent to an effective rational divisor.

Under the floor hypothesis, there is a bound on the number of lower steps depending on the initial smooth pullback and a common Cartier multiplier. Put

$$
L=h^*D,\qquad
N_\sigma(L)=\sum_ja_jE_j,\qquad
s(L)=\sum_ja_j,\qquad
\Lambda_X(L)=c_2(X)L+6s(L).
\tag{2}
$$

The coefficients $a_j$ are initially allowed to be real. Choose $q_0>0$ with $q_0D$ an integral Weil divisor, set $\rho=\rho(X)$, and define

$$
C_\rho=6^{2^{\rho-1}}3^{2^{\rho-1}-1},\qquad
I_\rho=\operatorname{lcm}\{1,2,\ldots,C_\rho\},\qquad
Q=q_0I_\rho.
\tag{3}
$$

Under the floor hypothesis, every sequence of actual strictly $D$-negative primitive steps in this category has

$$
\boxed{
N\le
\lfloor Qs(L)\rfloor
+\left\lfloor\frac{Q\Lambda_X(L)}2\right\rfloor.}
\tag{4}
$$

The independent qualitative proof gives, without the floor hypothesis,

$$
\boxed{Qa_j\in\mathbf Z_{\ge0}\quad\text{for every }j,}
\tag{5}
$$

and the rational positive part $P_\sigma(L)$ becomes nef and semiample after finitely many smooth flops. Thus the divisorial Zariski coefficients of the original rational pullback are rational, with a common denominator controlled by (3).

If $D$ is closed movable on $Y$, no divisorial step occurs in (1). The restored qualitative theorem therefore makes every rational closed movable class on such a canonical model nef and semiample on a small canonical model. Downstairs movability need not make $N_\sigma(h^*D)$ vanish: exceptional fixed components can occur in the smooth pullback. In contrast, the independent [smooth closed-movable theorem](small-wall-nef-trace-production.md) has zero negative part and requires no prime floor. If the initial smooth pullback $h^*D$ is itself closed movable, (11) makes every repair zero, so that case of the present argument also needs no prime floor.

## Input and invariant

The original numerical proof below combines three ingredients. Its prime floor is now conditional. Qualitative termination and rationality instead follow from [big-divisor boundary rationality](big-divisor-boundary-rationality.md): finite BCHM programs give interior denominators, lattice convexity gives boundary denominators, and the rational smooth movable positive part gives nonvanishing before the ordinary effective-boundary program is run. The following derivation of the explicit step budget retains the floor hypothesis.

* The stated floor hypothesis gives $c_2(V)E\ge-6$ for the negative-part and repair primes actually used. The [corrected prime Chern-floor proof](pseudoeffective-chern-flop-bound.md#the-prime-divisor-chern-floor) verifies it for its specified endpoint class; it does not cover arbitrary vertically nonnormal Type III endpoints.
* The [closed-movable Chern inequality](small-wall-nef-trace-production.md#nonnegative-chern-pairing-on-the-closed-movable-cone) gives $c_2(V)P\ge0$ for every real closed movable class. Together with the floor hypothesis on the support of $N_\sigma(A)$, this gives $\Lambda_V(A)\ge0$ for the pseudoeffective classes used here.
* [Canonical-small-flop lifting](canonical-small-flop-lifting.md) supplies smooth crepant sources on both sides of every canonical small flop. Its section-algebra argument can direct the upper flops by the trace of a specified relatively ample target divisor.

The second ingredient and the assumed floor imply the nonnegativity needed in (4):

$$
\Lambda_V(A)
=c_2(V)P_\sigma(A)
+\sum_E\sigma_E(A)\bigl(c_2(V)E+6\bigr)\ge0.
\tag{6}
$$

The new argument allows the pulled-back divisor to change by an effective exceptional repair. It accounts for that change before running the directed upper flops; it does not identify changing pullbacks with one unchanged strict transform.

## One common Cartier multiplier

The index statement used in [crepant-index-smoothing-transport.md](crepant-index-smoothing-transport.md#index-theorem-in-dimension-three) applies to all canonical models here, without a smoothing hypothesis. Precisely, [Han–Liu–Zhuang, *Effective termination of general type MMPs in dimension at most five*, version 1, Lemma 2.11](https://arxiv.org/html/2509.01501v1#S2.SS3) bounds the index of every integral rational-Cartier Weil divisor on a klt threefold in terms of its small discrepancies. For a Gorenstein canonical threefold, take the discrepancy interval $(0,1)$, upper count one, and total minimal log discrepancy one. The bound becomes

$$
6^{2^e}3^{2^e-1},
\tag{7}
$$

where $e$ counts exceptional discrepancy-zero primes.

Every discrepancy-zero prime over $Y_i$ must occur on its smooth crepant source $X_i$: a prime exceptional over smooth $X_i$ has positive discrepancy. Conversely every prime exceptional for $h_i$ has discrepancy zero. The relative Picard-number formula therefore gives

$$
e(Y_i,0)=\#\operatorname{Exc}_{\mathrm{div}}(h_i)
=\rho(X_i)-\rho(Y_i)\le\rho(X)-1.
\tag{8}
$$

The canonical divisors remain compatible zero divisors, so all the $Y_i$ are Gorenstein. Their rational singularities and strict smooth sources also give $H^1(Y_i,\mathcal O_{Y_i})=0$.

Pushforward and strict transform preserve integrality of the Weil divisor $q_0D_i$. Equations (7)–(8) consequently show that $QD_i$ is Cartier on every lower model, and $Qh_i^*D_i$ is Cartier on every smooth source. The least common multiple in (3), rather than the upper bound $C_\rho$ itself, supplies a simultaneous multiplier for all models.

No numerical dimension, volume, or effectivity hypothesis on $D_i$ enters this index argument. A fixed extraction matrix could give a smaller multiplier on one model; (3) supplies the uniform multiplier needed while the model changes.

## The repair identity

Consider one small lower step over its common contraction target $W$,

$$
Y_i\xrightarrow{f_i}W\xleftarrow{f_i^+}Y_{i+1},
$$

with $-D_i$ ample over $W$ and $D_{i+1}$ ample over $W$. Choose any smooth crepant lift of its two sides. On the current smooth source $X_i$, write

$$
L_i=h_i^*D_i,\qquad
M_i=\text{strict transform on }X_i
\text{ of }h_{i+1}^*D_{i+1}.
$$

The negativity lemma on a common resolution gives

$$
\boxed{L_i=M_i+R_i,\qquad R_i\ge0.}
\tag{9}
$$

The repair is supported on the $h_i$-exceptional primes: both divisors have the same coefficient at a prime mapping to a prime on the lower models. Since $QL_i$ and $QM_i$ are Cartier on smooth $X_i$, $QR_i$ is an integral effective divisor.

For a divisorial lower step $f_i:Y_i\to Y_{i+1}$, use the same smooth source and compose its resolution with $f_i$. The usual negative-contraction equality is

$$
D_i=f_i^*D_{i+1}+bF,\qquad b>0,
$$

where $F$ is the contracted prime. Thus (9) holds with

$$
M_i=(f_i\circ h_i)^*D_{i+1},\qquad
R_i=b\,h_i^*F>0.
\tag{10}
$$

Here the support may include the newly contracted prime as well as old exceptional primes. Again $QR_i$ is integral.

In both cases the crucial exact relation is

$$
\boxed{
N_\sigma(M_i)=N_\sigma(L_i)-R_i,
\qquad
P_\sigma(M_i)=P_\sigma(L_i).}
\tag{11}
$$

This remains valid when the unperturbed section spaces are empty. To see it for a small step, choose a rational ample divisor $A$ on $Y_i$, and transport its strict transform to $Y_{i+1}$. For positive rational $\epsilon$, the two lower divisors $D_i+\epsilon A$ and their strict transforms are big and have the same rational section spaces, by normality and the codimension-one identification. Pulling them to the smooth sources and then strictly transforming to $X_i$ identifies the spaces of rational functions; the associated effective zero divisors differ by the literal pullback repair $R_i+\epsilon S_i$. Asymptotic prime orders therefore differ by its coefficients. Let $\epsilon\downarrow0$.

All perturbation directions used upstairs are big, even if they are not ample. Such directions compute the same $\sigma$ limit, by the homogeneity-and-subadditivity sandwich proved in [pseudoeffective-chern-flop-bound.md](pseudoeffective-chern-flop-bound.md#fixed-negative-part-under-a-small-map). This establishes (11) coefficientwise. For a divisorial step, perturb $D_{i+1}$ by an ample divisor on $Y_{i+1}$ and pull that perturbation back. The effective exceptional difference (10) gives equality of the lower section spaces and the same argument proves (11).

In particular, (11) implies $R_i\le N_\sigma(L_i)$. It is an actual decrease of the existing negative part, not the introduction of a new uncontrolled fixed divisor.

## Repair decreases the corrected Chern quantity

Write $R_i=\sum_Er_EE$. Equation (11) gives

$$
s(M_i)=s(L_i)-\sum_Er_E,
$$

and hence

$$
\boxed{
\Lambda_{X_i}(M_i)-\Lambda_{X_i}(L_i)
=-\sum_Er_E\bigl(c_2(X_i)E+6\bigr)\le0.}
\tag{12}
$$

Every nonzero repair lowers the negative-part mass by at least $1/Q$, because $QR_i$ is integral. The raw Chern pairing may increase at such a repair; equation (12) is why that increase does not invalidate the termination budget.

After a divisorial lower step, the smooth source has not changed and its new pullback is $M_i$, so this accounts for the entire step. For a small step, the remaining task is to move $M_i$ to the next smooth crepant source in a controlled direction.

## A directed lift for the repaired divisor

For the small lower step, choose an ample Cartier divisor $A_W$ on $W$ and an integer $m$ sufficiently large that

$$
D_{i+1}+m(f_i^+)^*A_W
$$

is ample on $Y_{i+1}$. Its pullback to a smooth crepant resolution is nef and big, with a basepoint-free positive multiple. Its strict transform on $X_i$ is

$$
M_i+m(f_i\circ h_i)^*A_W,
\tag{13}
$$

which has a movable effective multiple.

Run the directed program for (13) over $W$, as in the [movable-trace lifting construction](canonical-small-flop-lifting.md#the-movable-trace). Movability rules out divisorial steps upstairs. Every step is a smooth flop; because it is over $W$, its negative direction is exactly $M_i$. The effective directed-flop termination theorem used in that construction gives a finite program. Its relative section algebra is the ample algebra of the specified $Y_{i+1}$, so the resulting smooth endpoint maps crepantly to $Y_{i+1}$.

Throughout this upper sequence, $M_i$ is pseudoeffective, $QM_i$ is Cartier, and its $\sigma$ coefficients are unchanged by strict transform. Each strictly negative upper flop therefore lowers $\Lambda$ by at least $2/Q$, using the smooth Chern transformation formula. It changes $s$ by zero.

If $R_i=0$, the upper sequence must contain a strictly negative flop. In that case $M_i=L_i=h_i^*D_i$. A curve on $Y_i$ contracted by $f_i$ is dominated by a curve on its smooth resolution, and the latter has negative $L_i$-degree. Thus (13) is not nef over $W$ on the initial smooth source. A zero-length upper program cannot already realize its nef endpoint.

Consequently every nontrivial lower step has either a nonzero repair or at least one strictly negative upper flop. The direction of the upper flops is the **repaired** $M_i$, not the unrepaired $L_i$.

## Termination and existence of the next step

The mass $s$ is nonnegative and decreases only at repairs. There can be at most $\lfloor Qs(L)\rfloor$ nonzero repairs. Under the floor hypothesis, the quantity $\Lambda$ is nonnegative by (6), does not increase at repairs, and decreases by at least $2/Q$ at every strictly negative upper flop. There can therefore be at most $\lfloor Q\Lambda_X(L)/2\rfloor$ such upper flops. The preceding paragraph proves the lower-step bound (4).

It remains to verify that the program can advance whenever the current $D_i$ is not nef. Choose a curve of negative $D_i$-degree and a small rational ample perturbation $D_i+\epsilon H$ still negative on that curve. This is a big rational class, so a sufficiently small effective representative gives a klt boundary. Its cone and contraction theorem supplies a negative primitive extremal ray. The ray is also $D_i$-negative, since $H$ is ample.

Pseudoeffectivity excludes a fiber-type contraction. A divisorial step has a $\mathbf Q$-factorial canonical target with compatible zero canonical divisor, and its smooth crepant source is obtained by composition. A small step has the usual klt flip; because the underlying canonical class is zero, this is a canonical flop. Relative Picard number one makes the strict transform of $D_i$ ample on the flipped side. Its smooth crepant lift exists by the cited lifting theorem.

Thus another step exists until nefness is reached. Under the floor hypothesis, bound (4) prevents an infinite choice of steps. Without that hypothesis, existence of a finite choice is supplied by the independent boundary proof rather than this numerical argument. This argument does not assume that $D$ was already a log boundary; the big boundaries are used only to produce the individual actual contractions.

## Semiampleness and rationality

Choose a finite program supplied by the independent qualitative theorem. At its final lower model, accepted numerical semiampleness applies to the klt pair $(Y_N,0)$ and nef divisor $D_N$. Since $H^1(Y_N,\mathcal O_{Y_N})=0$, numerical equivalence of rational line bundles is rational-linear equivalence; therefore $D_N$ is semiample, as explained in [accepted-semiampleness-branch-closure.md](accepted-semiampleness-branch-closure.md#exact-source-and-conversion).

The section ring is unchanged across a small lower map by normality. Across a divisorial step, (10) and the effective exceptional pushforward identity give the same equality for sufficiently divisible multiples. Thus the initial $D$ has a nonzero effective multiple and a finitely generated rational section ring.

The final smooth pullback $L_N=h_N^*D_N$ is nef, so $N_\sigma(L_N)=0$. Equation (11) removes negative-part coefficients only in integral multiples of $1/Q$, and the intervening upper flops preserve those coefficients. Transport all prime labels back to $X$; the final zero negative part shows that the initial $N_\sigma(L)$ is the sum of finitely many effective repairs with coefficients in $\frac1Q\mathbf Z$. This proves (5).

At every repair the positive part stays unchanged, and across every upper flop it is strictly transformed. Hence $P_\sigma(L)$ corresponds on the final smooth source to $L_N$. This proves the asserted nef and semiample model for the rational positive part.

## Consequence for the canonical endpoint

If $D$ is closed movable on $Y$, a negative divisorial ray would be swept by curves in its exceptional prime, contradicting nonnegativity of a closed movable divisor on a general such curve. Thus (1) is entirely small in that case. The independently restored existence theorem gives

$$
\boxed{
\overline{\operatorname{Mov}}^1(Y)\cap N^1(Y)_{\mathbf Q}
=\bigcup_{Y\dashrightarrow Y'\text{ small canonical}}
\operatorname{Nef}(Y')_{\mathbf Q}.}
\tag{14}
$$

The right side consists of semiample classes under the accepted input. Each small model has a smooth crepant source birational to $X$. The independent boundary theorem applies even when a downstairs movable divisor has exceptional fixed components in its smooth pullback.

For an optimal nonfibered canonical endpoint of [nonbig-support-terminal-reduction.md](nonbig-support-terminal-reduction.md), the closed effective and movable cones agree, while every nonzero effective divisor is big. The restored statement (14) therefore implies

$$
\boxed{
\partial\overline{\operatorname{Eff}}(Y)
\cap N^1(Y)_{\mathbf Q}=\{0\}.}
\tag{15}
$$

The independent denominator theorem excludes irrational exceptional $\sigma$ coefficients at a rational boundary and restores (5) without the floor. Rational polyhedrality of the closed pseudoeffective cone therefore forces this endpoint to have Picard number one.

More generally, suppose the original smooth nonfibered $X$ has rational polyhedral closed pseudoeffective cone. Small maps preserve that cone, and the pushforward of a rational polyhedral cone under a crepant divisorial morphism is rational polyhedral. The pushforward equals the target pseudoeffective cone: one inclusion follows from pushforward of effective approximations, and the other from pullback of pseudoeffective classes. Its optimal canonical endpoint is consequently rank one by the restored qualitative theorem.

Neither (15) nor this rank-one reduction supplies a uniform polarization or bounds the geometry of all rank-one canonical targets. The independent proof restores rational nonvanishing and a finite terminating choice for each rational pseudoeffective divisor, but not the Chern-based numerical budget (4), a universal prime floor, or an absolute Hodge bound.
