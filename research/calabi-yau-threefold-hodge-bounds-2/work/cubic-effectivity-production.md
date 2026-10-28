# Removing the common trace factor from the cubic boundary

Date: 2026-10-28. Starting state: `b151f8f`. Status: a new actual boundary improvement, an effective-pair construction when the remaining negative primes have no represented source sheet, and a precise local obstruction; proofs below are pending separate mathematical review. No universal effective cubic target is asserted.

## Result

Keep the actual non-Galois cubic field $R\subset F=\mathbf C(X)$, with $R$ rationally connected and $X$ smooth strict Calabi–Yau. Use the compatible model construction of [rc-branch-production.md](rc-branch-production.md), and prepare a smooth projective target $Q$ on which the full branch support together with the existing boundary and pencil support is simple normal crossing. On a smooth common source resolution,

$$
\pi:W\to X,\qquad q:W\to Q,
\qquad
K_W^{\Omega}=q^*C+Z,
\qquad C,Z\ge0.
\tag{1}
$$

The pullback $q^*C$ and $Z$ are exceptional over $X$. Write

$$
\Gamma=\Delta-C-\frac13q_*Z,
\qquad
\Lambda=\Gamma+C=\Delta-\frac13q_*Z,
\tag{2}
$$

where $\Delta$ is the ordinary averaged branch boundary. The previous work proves that $(Q,\Lambda)$ is $1/3$-sub-lc, but $\Lambda$ can be negative.

**Theorem A.** There is a canonically determined effective integral divisor $B$ on this target such that

$$
\boxed{
q^*B\le Z,\qquad
C^*=C+B,\qquad
Z^*=Z-q^*B\ge0,\qquad
\Lambda^*=\Lambda+B.
}
\tag{3}
$$

This is an actual improvement of the boundary on the unchanged field and target. The pullback $q^*C^*$ is still entirely exceptional over $X$, $h^0(Q,mC^*)=1$ for every $m\ge0$, and $(Q,\Lambda^*)$ remains $1/3$-sub-lc. The support of $B$ lies in the old strictly negative support of $\Lambda$, so the prepared normal-crossing support is preserved.

At a target prime, write $z_i$ for the old residual coefficient upstairs and $e_i$ for its ramification index. The operation is explicit:

$$
\boxed{b_D=\min_i\left\lfloor\frac{z_i}{e_i}\right\rfloor.}
\tag{4}
$$

After it, the cubic residual possibilities are exactly the following necessary profiles, with the unramified profile written on geometric sheets:

| Cubic inertia | Remaining residual coefficients | Coefficient of $\Lambda^*$ |
| --- | --- | --- |
| $(3)$ | $z=0$ or $1$ | $2/3$ or $1/3$ |
| $(2,1)$ | $(z_r,z_u)=(1,0)$ | $0$ |
| $(2,1)$ | $(z_r,z_u)=(0,k)$, $k\ge0$ | $(1-k)/3$ |
| Identity | $(0,0,k)$, $k\ge0$ | $-k/3$ |

In particular every coefficient at a totally ramified cubic prime is now strictly positive. Only the two displayed asymmetric profiles can remain negative.

**Theorem B.** Suppose every remaining negative prime is contained in $\operatorname{Supp}C^*$. Equivalently, by the table, no remaining negative prime has a sheet represented by a prime divisor of the original $X$. Then an explicit effective uniformly klt pair is produced on $Q$ by raising those internal negative coefficients to zero. Its good log MMP gives a projective model $Q_0$ of the same field $R$ whose actual canonical norm boundary satisfies

$$
\boxed{\Gamma_0\ge0,\qquad
(Q_0,\Gamma_0)\text{ is }1/3\text{-lc},\qquad
3(K_{Q_0}+\Gamma_0)\sim0.}
\tag{5}
$$

Thus effectivity is constructed in this geometric sector; it is not assumed as an initial boundary hypothesis. Every retained extracted normalization prime has source log discrepancy two and is an ordinary curve-blowup valuation. This last statement is only divisorial: it does not prove that the finite normalization is canonical or bound its higher singularities.

When external negative primes remain, their form is now precise. They have a represented source sheet and an extracted sheet, and no further positive divisorial rescaling of (1) along such a prime can preserve the effective excess or the exceptional-pullback property. A tame local example below shows that arbitrarily large reverse residual coefficients survive all the common-factor and trace constraints.

## Why the prepared finite normalization permits division

Factor $q$ as

$$
W\xrightarrow{h}V\xrightarrow{p}Q,
\qquad V=\operatorname{Norm}_F(Q).
\tag{6}
$$

The normal finite cover is unramified outside the prepared full normal-crossing branch support. [Abramovich–Denef–Karu, Lemma 3.3](https://personal.math.ubc.ca/~karu/papers/weaktor.pdf) makes it toroidal. Locally it is a quotient of a Kummer cover; its singularities are rational. The relevant toric statement is [Danilov, *The geometry of toric varieties*, §8.5](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/danilov.pdf).

Consequently

$$
\boxed{h_*\omega_W=\omega_V.}
\tag{7}
$$

For example, rationality gives $Rh_*\mathcal O_W=\mathcal O_V$, and Grothendieck duality gives (7). The rational-singularity and duality formulation is discussed in [Kovács, *A characterization of rational singularities*](https://sites.math.washington.edu/~kovacs/current/papers/Kovacs__A_characterization_of_rtl_singularities.pdf). Only the ordinary canonical sheaf is used here; no analogous assertion for all reflexive pluricanonical powers is needed.

The extension in (7) can also be seen directly on a toric chart. A canonical monomial form has pairing at least one with every primitive ray of the cone. Its pairing with a new primitive ray in a toric resolution is positive and integral, hence again at least one. Thus every regular canonical form extends across the additional divisors. The property is local for toroidal charts and survives further smooth resolution.

No Gorenstein or canonical-singularity assertion about $V$ is being made. Rationality is enough for (7); this distinction matters for the division below.

## The actual trace functional and its common divisor

Equation (1) makes the fixed form $\Omega_X$ a regular section of

$$
\omega_W\otimes q^*\mathcal O_Q(-C).
$$

Push it through (7). Finite duality, [Stacks Project, Remark 48.20.12](https://stacks.math.columbia.edu/tag/0AX4), identifies the resulting section with a homomorphism

$$
\lambda:p_*\mathcal O_V\longrightarrow\omega_Q(-C).
\tag{8}
$$

Generically this is the actual finite-field trace pairing with the residual form. Its value at the unit is zero, since the trace of the source volume form is a regular top form on the rationally connected target. The functional itself is nonzero by nondegeneracy of the field trace pairing.

Let $B\ge0$ be the divisorial common zero of the image, defined by

$$
\boxed{(\operatorname{im}\lambda)^{**}=\omega_Q(-C-B).}
\tag{9}
$$

Because $Q$ is smooth, $B$ is Cartier. The image sheaf is contained in its reflexive hull, so (8) factors regularly through $\omega_Q(-C-B)$ on all of $Q$, not only away from codimension two. Finite duality turns the factored map into a section of

$$
\omega_V\otimes p^*\mathcal O_Q(-C-B).
$$

Using (7) and projection formula, this section extends to $W$. Under the natural inclusion into $\omega_W$, it is the original form $\Omega_X$. Therefore

$$
K_W^{\Omega}-q^*(C+B)\ge0,
$$

proving (3). This is the all-valuation argument missing from a merely coefficientwise subtraction on the finite model: regularity in the canonical module is promoted to regularity on the actual smooth resolution.

Since $q^*C^*\le K_W^{\Omega}$, its support is exceptional over $X$. Any rational section of $mC^*$ pulls back with possible poles only on that exceptional support, hence becomes a regular function on projective $X$. Thus

$$
\boxed{h^0(Q,mC^*)=1\quad\text{for all }m\ge0.}
\tag{10}
$$

The source discrepancy calculation with $Z^*$ gives, for every valuation $u$ of $R$,

$$
A_{Q,\Lambda^*}(u)
=\frac13\sum_i f_i\bigl(A_W(v_i)+v_i(Z^*)\bigr)
\ge\frac13.
\tag{11}
$$

The intrinsic norm sub-boundary $\Gamma$ has not changed: $\Lambda^*=\Gamma+C^*$. Thus the operation increases the chosen residual boundary without altering the field or discarding the rational Hurwitz multiplier.

The new $C^*$ need not be the actual pencil base divisor, and its restriction to the generic target surface need not be the original image polarization. The original $H_{\mathrm{image}}$ remains unchanged. What is retained is the exact canonical decomposition, exceptional pullback, rigidity, and norm identity required for the later pair argument.

## The exact divisorial factor

Work at a target prime $D$ over its discrete valuation ring. After an unramified extension, a branch of index $e$ has parameter $t=x^e$. If the residual canonical form has order $z$ there, then relative to a pulled-back target top form its multiplier has order

$$
z+1-e.
$$

Finite duality says that the trace functional is divisible by $t^b$ exactly when division of the canonical form by $t^b$ remains in the dualizing module. At every source branch this is precisely

$$
z_i-e_i b\ge0.
$$

This proves (4). The residue-field trace is nondegenerate, so residue degrees do not change the minimum; one may equivalently compute after a faithfully flat henselian or unramified extension.

If $b_D\ge1$, then

$$
\frac13\sum_i f_i z_i\ge b_D,
\qquad
\lambda_D=\Delta_D-\frac13\sum_i f_i z_i
\le\frac23-b_D<0.
\tag{12}
$$

Thus $B$ is supported on the old strictly negative part of $\Lambda$. In particular the normal-crossing union prepared at the start still contains the support of $C^*$ and $\Lambda^*$.

The divisor $B$ is maximal among effective integral divisors on this fixed $Q$ which can be added to $C$ while keeping the residual form regular on $W$. Necessity follows at the finite-cover prime valuations from (4), and the duality argument proves that the maximal divisorial choice actually extends at every higher valuation. After the operation the trace functional has no divisorial common factor.

## Cubic trace makes the residual list explicit

The following trace restrictions are consequences of the already established cubic trace theorem in [cubic-resolvent-geometry.md](cubic-resolvent-geometry.md); their use after the actual common-factor operation is new here.

For transposition inertia, let $z_r,z_u$ be the residual coefficients of the ramified and unramified cubic sheets. If the current coefficient of $C$ is $c$, then

$$
A_r=2c+z_r+1,
\qquad A_u=c+z_u+1.
$$

The trace inequality $A_r\le2A_u$, together with its strict-inequality parity rule, says either

$$
z_r=2k\le2z_u,
\quad\text{or}\quad
z_r=2z_u+1.
\tag{13}
$$

In the first case (4) subtracts $b=k$, leaving $(z_r^*,z_u^*)=(0,z_u-k)$. In the second case it subtracts $b=z_u$, leaving $(1,0)$. This proves the two transposition rows of the table.

For three-cycle inertia, the unique residual coefficient satisfies $z\not\equiv2\pmod3$, because the source log discrepancy is not divisible by three. Subtracting $3\lfloor z/3\rfloor$ leaves $z^*=0$ or $1$, proving strict positivity at every such branch prime.

For trivial inertia, the orders of the three conjugate residual forms are the three geometric residual coefficients. Their sum is zero as forms, so the minimum order cannot occur only once. Removing their common minimum leaves $(0,0,k)$. If $k>0$, the exceptional geometric sheet has residue degree one; the two zero sheets may be two distinct primes or one residue-degree-two prime.

The remaining negative coefficients therefore have one of two forms:

$$
\begin{array}{c|c|c}
\text{inertia}&\text{residual profile}&\lambda_D^*\\ \hline
1&(0,0,k),\ k>0&-k/3\\
C_2&(z_r^*,z_u^*)=(0,k),\ k\ge2&(1-k)/3.
\end{array}
\tag{14}
$$

These are necessary local profiles, not global existence statements.

## Negative support inside the rigid divisor can be completed effectively

Let $N_{\mathrm{in}}$ be the positive divisor obtained by taking the absolute values of negative coefficients of $\Lambda^*$ on primes contained in $C^*$. Set

$$
\widehat\Lambda=\Lambda^*+N_{\mathrm{in}},
\qquad
\widehat C=C^*+N_{\mathrm{in}}.
\tag{15}
$$

This raises exactly those internal coefficients to zero. All coefficients of $\widehat\Lambda$ are still at most $2/3$, and its support remains normal crossing. Thus the resulting sub-pair remains $1/3$-lc, independently of whether an external negative coefficient survives.

The divisor $\widehat C$ has the same support as $C^*$. Its full pullback is therefore still exceptional over $X$, so the section argument proving (10), for sufficiently divisible multiples, gives

$$
\boxed{\kappa(Q,\widehat C)=0,
\qquad K_Q+\widehat\Lambda\sim_{\mathbf Q}\widehat C.}
\tag{16}
$$

This step need not preserve an effective expression $K_W-q^*\widehat C$. It instead uses the prepared normal-crossing support for the discrepancy bound and the exceptional support for rigidity. Those two properties are sufficient for the following ordinary-pair MMP.

For a negative prime in (14), if its coefficient $c_D^*$ in $C^*$ is positive, all source discrepancies satisfy $A_X(v_i)=e_i c_D^*+z_i^*+1\ge2$, and its full inverse image is exceptional. If $c_D^*=0$, the zero residual entries give primes with $A_X=1$, while the positive residual entry gives an extracted prime. Thus every external negative prime is an actual mixed-sheet obstruction, and every negative prime with no represented sheet is internal.

Consequently, under the hypothesis of Theorem B, $\widehat\Lambda$ is an ordinary effective uniformly klt boundary. Run its accepted good log MMP. It extracts no target divisor; semiampleness and (16) make the effective pushforward of $\widehat C$ rationally linearly trivial, hence zero. At the endpoint

$$
\Gamma_0=\widehat\Lambda_0\ge0,
\qquad
3(K_{Q_0}+\Gamma_0)\sim0.
$$

The equality with the actual norm boundary follows by pushing $\widehat\Lambda=\Gamma+\widehat C$ and contracting $\widehat C$. This proves (5). Thus the ordinary MMP is licensed by a boundary constructed from the original possibly negative one; the remaining hypothesis concerns explicit represented/extracted sheets, rather than presupposing effectiveness.

At a retained prime, $c_D^*=0$. Effectivity and the table leave source discrepancies only one or two. Every retained extracted prime is therefore the ordinary blowup valuation of a source curve. This does not prove canonical singularities of the finite normalization: higher valuations and its conductor still require control.

The endpoint is eligible for the effective-boundary comparisons of [effective-boundary-production.md](effective-boundary-production.md). Its zero transposition primes can still occur; no complete marking or absence of the reverse zero orientation has been produced here.

## A sharp tame local obstruction after saturation

The reverse profile in (14) survives the trace and common-factor conditions with arbitrarily large $k$. This can be seen in a formal local cubic algebra; it is not a global Calabi–Yau counterexample.

Let $A=\mathbf C[[t]]$ and

$$
\mathcal S=A\oplus A[x]/(x^2-t).
$$

It represents the unramified and ramified parts of a completed cubic cover at a transposition prime. Relative to a target top-form generator, choose the multiplier

$$
u=\bigl(-2t^k,\ x^{-1}+t^k\bigr),
\qquad k\ge2.
\tag{17}
$$

The unramified part has residual canonical order $k$. Since $dt=2x\,dx$ on the other part, its canonical form is a unit multiple of $(1+xt^k)\,dx$, of residual order zero. Moreover

$$
\operatorname{Tr}_{\mathcal S/A}(u)
=-2t^k+2t^k=0.
$$

The functional $a\mapsto\operatorname{Tr}(ua)$ has unit image: take $a=(0,x)$ to obtain $2$. Thus it has no divisorial common factor, while

$$
\boxed{(z_r,z_u)=(0,k),\qquad\lambda=(1-k)/3<0.}
\tag{18}
$$

This verifies that the residual negative pattern is compatible with tame normal-crossing local geometry, a regular trace-free dualizing form, and the completed common-factor operation. Global completeness of the original canonical section space could impose further restrictions, but none of these local inputs excludes it.

There is an additional exact obstruction at an external negative prime: at least one represented sheet has residual coefficient zero. Adding any positive rational multiple of that target prime to $C^*$ would make the new excess negative on that sheet and put a represented prime into the pullback of the auxiliary divisor. Hence the effective-excess and rigidity arguments cannot be continued there by further scalar division.

## Remaining requirement

The new operation removes all common divisorial trace loss and forces the totally ramified cubic boundary to be positive. It also constructs an effective ordinary pair, and hence an actual effective norm-boundary endpoint, whenever the remaining negative primes have no represented source sheet.

The surviving external obstructions are exactly the two mixed patterns (14). The reverse zero orientation is the adjacent transposition value $k=1$; its further control remains the separate geometric task identified in the preceding note. No field change, contraction of the mixed external support, or additional canonical generator eliminating it is proved here.

The rational Hurwitz multiplier remains a function of $F$, and only its legitimate trace and finite-duality operations are used. No uniform ramification or normal-closure Kodaira-dimension shortcut is asserted. The unrestricted Hodge-bound proposition remains unresolved.
