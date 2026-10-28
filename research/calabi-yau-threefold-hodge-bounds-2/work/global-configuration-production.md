# Producing primitive contractions from the full crepant inventory

Date: 2026-10-28. Starting state: `b151f8f`. Status: new application of directed-flop termination, with an exact arithmetic-irregularity identity and a restriction on the preceding shared-section mechanism. The deductions below await separate mathematical review. Every exceptional prime can be exposed individually on a smooth flop model. A simultaneous model, a bound for the number of ordinary steps, and an absolute bound for the full resolution charge are not produced.

## Result

Let

$$
F:X\longrightarrow Z
$$

be a projective crepant resolution of a normal projective canonical Gorenstein threefold, with $X$ smooth strict Calabi–Yau. Let $E$ be any prime divisor exceptional over $Z$. It need not be primitive on $X$, normal, or disjoint from the other exceptional divisors. Put

$$
q(E)=h^1(E,\mathcal O_E).
\tag{1}
$$

**Theorem.** There is a finite sequence over $Z$

$$
X=X_0\dashrightarrow X_1\dashrightarrow\cdots\dashrightarrow X_m
\xrightarrow{\pi}Y,
\tag{2}
$$

in which every $X_j$ is smooth projective Calabi–Yau, each dashed arrow is a flop negative on the strict transform $E_j$, and $\pi$ is a primitive crepant divisorial contraction with exceptional divisor exactly $E_m$. No other exceptional prime disappears before this last step.

Let $S=\pi(E_m)$ with its reduced structure. It is either a point or an integral projective curve. For the $j$th flop, let $\gamma_j$ be the primitive integral numerical generator of the contracted ray, let $n_{j,d}\ge0$ be its local deformation counts, and set

$$
a_j=-E_j\cdot\gamma_j\in\mathbf Z_{>0}.
$$

Then

$$
\boxed{
q(E)=h^1(S,\mathcal O_S)
+\sum_{j=0}^{m-1}\sum_{d>0}
n_{j,d}\binom{a_jd+1}{3}.
}
\tag{3}
$$

The first term is zero for a point and equals the arithmetic genus for a curve. In particular,

$$
\boxed{
\sum_{\substack{j,d\\a_jd\ge2}}n_{j,d}\le q(E).
}
\tag{4}
$$

This is a bound on the higher-intersection contributions in the actual exposure, independent of any polarization volume. Terms with $a_jd=1$ have zero cost in (3).

If $q(E)=0$, every nonzero $n_{j,d}$ has $a_j=d=1$, and a curve centre $S$ is a smooth $\mathbf P^1$. This statement does not identify an analytic width-one flop when $E$ is singular: the number $n_{j,1}$ can still be larger than one.

If $E$ is smooth, there is a stronger geometric conclusion. Every preceding flop contracts a disjoint collection of actual $(-1,-1)$ curves, each a $(-1)$ curve on $E_j$. The surface $E_{j+1}$ is their ordinary surface blowdown and remains smooth. Thus a smooth rational exceptional prime is exposed by actual ordinary flops and ends at a point or a smooth rational curve.

## Exposing a prime on a smooth model

An effective nonzero exceptional divisor cannot be nef over $Z$, by the birational negativity lemma; see [Kollár, *Families of Varieties of General Type*, Lemma 11.60](https://web.math.princeton.edu/~kollar/FromMyHomePage/modbook-final.pdf), which records Kollár–Mori, Lemma 3.39. Choose a sufficiently small positive rational $\epsilon$ so that $(X,\epsilon E)$ is klt. The relative cone and contraction theorems therefore supply an $E$-negative extremal contraction over $Z$.

Every curve in the negative ray lies in $E$: an effective Cartier divisor has nonnegative intersection with a curve not contained in its support. If the contraction is divisorial, its contracted prime must consequently be $E$. It has relative Picard number one, so this is the required primitive contraction. A fibre-type contraction over $Z$ is impossible because the varieties in question are birational to $Z$.

If the contraction is small, it is crepant since $K_X\sim0$. [Kollár, *Flops*, Theorem 2.4](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/935429C246CD9BA763F639D42166A39D/S0027763000001240a.pdf/div-class-title-flops-div.pdf#page=3) supplies its flop and preserves smoothness. The resulting variety is projective over the projective $Z$, and the strict transform of $E$ is still a nonzero effective exceptional prime. Repeat.

All these flops are directed by one fixed effective divisor and its strict transforms. [Kollár, Theorem 3.5](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/935429C246CD9BA763F639D42166A39D/S0027763000001240a.pdf/div-class-title-flops-div.pdf#page=6) makes their sequence finite. At its end the surviving $E_m$ still cannot be nef over $Z$, so the next negative extremal contraction must be divisorial. This proves (2).

The final target $Y$ of (2) is canonical and Gorenstein. Indeed the contraction is crepant, and the nowhere-zero three-form on the smooth source gives a canonical Weil divisor linearly equivalent to zero downstairs; it is therefore Cartier. In particular $Y$ has rational singularities. The proof has used no classification of exceptional surfaces or smoothness assertion about a curve centre.

## Arithmetic irregularity of an exceptional prime

For every $r\ge0$,

$$
h^0(X,\mathcal O_X(rE))=1.
\tag{5}
$$

A section is a rational function with possible poles only on an exceptional divisor. On normal $Z$ it has no codimension-one pole, hence is a global regular function; projectivity makes it constant. The same argument applies to every $E_j$ over $Z$.

Adjunction gives $\omega_E\simeq\mathcal O_E(E)$, because $E$ is a Cartier divisor in a smooth Calabi–Yau threefold. The sequence

$$
0\longrightarrow\mathcal O_X
\longrightarrow\mathcal O_X(E)
\longrightarrow\mathcal O_E(E)
\longrightarrow0
$$

together with (5) and $H^1(X,\mathcal O_X)=0$ yields $H^0(E,\omega_E)=0$. Serre duality on the projective Gorenstein surface $E$ therefore gives

$$
\boxed{h^2(E,\mathcal O_E)=0,\qquad
\chi(\mathcal O_E)=1-q(E).}
\tag{6}
$$

These statements allow nonnormal $E$. The number $q(E)$ is its arithmetic irregularity, not automatically the genus of the normalization's Stein base.

Riemann–Roch on the smooth threefold, applied to $\mathcal O_X(-E)$ and the restriction sequence, gives

$$
\boxed{12\chi(\mathcal O_E)=2E^3+c_2(X)E.}
\tag{7}
$$

## Exact consumption along the flop sequence

Write

$$
\sigma_{1,j}=\sum_{d>0}d\,n_{j,d},
\qquad
\sigma_{3,j}=\sum_{d>0}d^3n_{j,d}.
$$

[Wilson, *Flops, Type III contractions and Gromov–Witten invariants on Calabi–Yau threefolds*, Proposition 2.1 and equations (2.1.1)–(2.1.2)](https://arxiv.org/pdf/alg-geom/9707008v4#page=4) gives the following changes for a divisor $D$ and its strict transform:

$$
(D^+)^3=D^3-(D\cdot\gamma_j)^3\sigma_{3,j},
\qquad
c_2(X_{j+1})D^+=c_2(X_j)D+2(D\cdot\gamma_j)\sigma_{1,j}.
\tag{8}
$$

The integers $n_{j,d}$ count the $(-1,-1)$ curves of numerical class $d\gamma_j$ in a local deformation; in particular they are nonnegative. Only this type-I formula is used here, not a classification of type-III centres.

For $D=E_j$, equations (7)–(8) give

$$
\begin{aligned}
\chi(\mathcal O_{E_{j+1}})-\chi(\mathcal O_{E_j})
&=\frac{a_j^3\sigma_{3,j}-a_j\sigma_{1,j}}6\\
&=\sum_{d>0}n_{j,d}\frac{(a_jd)^3-a_jd}{6}\\
&=\sum_{d>0}n_{j,d}\binom{a_jd+1}{3}.
\end{aligned}
\tag{9}
$$

Equation (6) turns this into a decrease of $q(E_j)$. Each summand is a nonnegative integer, and it is positive precisely when $a_jd\ge2$.

It remains to identify the final value. Since $\pi$ is primitive and divisorial, $-E_m$ is $\pi$-ample. Rational singularities and relative Kawamata–Viehweg vanishing give

$$
R^i\pi_*\mathcal O_{X_m}=0,
\qquad R^i\pi_*\mathcal O_{X_m}(-E_m)=0
\quad(i>0).
$$

The pushforward $\pi_*\mathcal O_{X_m}(-E_m)$ is exactly the radical ideal $\mathcal I_S$. A regular function vanishes along the reduced image $S$ if and only if its pullback vanishes to positive integral order along the reduced prime $E_m$. The restriction sequence consequently gives

$$
\pi_*\mathcal O_{E_m}=\mathcal O_S,
\qquad R^i\pi_*\mathcal O_{E_m}=0\quad(i>0).
\tag{10}
$$

Thus $q(E_m)=h^1(S,\mathcal O_S)$. Summing (9) proves (3), and (4) follows. If the final curve has arithmetic genus zero, its normalization genus and its nonnegative singularity delta invariant both vanish, so it is a smooth rational curve.

## A smooth divisor undergoes only ordinary surface blowdown

Assume $E_j$ is smooth, and let $C$ be an irreducible curve contracted in the next $E_j$-negative small contraction. The restriction to $E_j$ is a proper birational surface contraction after factoring through the normalization of its image. Its exceptional intersection matrix is negative definite, so $C^2_{E_j}<0$. Adjunction also gives

$$
K_{E_j}C=E_jC<0.
$$

The surface genus formula now forces

$$
C\simeq\mathbf P^1,
\qquad C^2_{E_j}=K_{E_j}C=-1.
\tag{11}
$$

Two such curves cannot meet: their $2\times2$ intersection matrix would have diagonal $(-1,-1)$ and a positive integral off-diagonal entry, contradicting negative definiteness. The normal sequence is

$$
0\longrightarrow\mathcal O_C(-1)
\longrightarrow N_{C/X_j}
\longrightarrow\mathcal O_C(-1)
\longrightarrow0,
$$

which splits. The flop is therefore an ordinary flop at each of these disjoint curves, and its strict transform of $E_j$ is their smooth surface blowdown. Induction proves the smooth assertion in the theorem.

If $M$ is the total number of curves flopped in this smooth case, then

$$
\boxed{E_m^3=E^3+M,
\qquad c_2(X_m)E_m=c_2(X)E-2M,
\qquad q(E_m)=q(E).}
\tag{12}
$$

For a smooth rational $E$, the potential $q(E)=0$ therefore gives no bound for $M$. A surface can lose many $(-1)$ curves while its arithmetic irregularity remains zero. The theorem has produced the ordinary operation; it has not bounded its length uniformly over sources.

## The original polarization is not a common budget after exposure

Let $H$ be the original integral nef-big class, with strict transforms $H_j$, and put

$$
c=c_2(X)H,
\qquad u=c_2(X)E,
\qquad h_j=H_j\cdot\gamma_j.
$$

There is no assertion that every $H_j$ is nef. Formula (8) gives the exact transport

$$
\boxed{
c_2(X_m)(H_m+tE_m)
=c+tu+2\sum_{j=0}^{m-1}(h_j-ta_j)\sigma_{1,j}
}
\tag{13}
$$

for every real $t$. In the smooth case this is the sum over the actual ordinary curves, with $a_j=1$ when each curve is written individually.

If a sequence is followed by the actual nef path $H+tE$, and $t_j$ is a wall parameter, then $h_j=t_ja_j$. On its successive nef intervals the Chern pairing is consequently continuous and piecewise linear, with slope dropping by $2a_j\sigma_{1,j}$ at that wall. Its endpoint expression is

$$
c+tu-2\sum_j a_j\sigma_{1,j}(t-t_j).
\tag{14}
$$

This description retains the required wall and nef-path premise; an arbitrary exposing sequence has only (13). In particular, the original $c$ cannot replace the transported value $c_2(X_m)H_m$. Even an ordinary flop can add $2H_jC$ to it. Independent exposures of different primes therefore do not automatically yield additive charges against one common original polarization.

## The shared-section mechanism is point-centred over a fixed target

Suppose $E_1,\ldots,E_k$, $k\ge3$, are the primitive $\mathbb F_1$ divisors in [the shared-section theorem](residual-resolution-production.md), and suppose they all belong to the exceptional inventory of this same $F:X\to Z$. Their common negative section $C$ must map to a point under $F$.

Indeed, if $F(C)$ were a curve, every $E_i$ would map onto that curve. At a general point of it, a transverse surface section of $Z$ has a Du Val singularity, and its pullback is the minimal resolution. At any preimage point on $C$, the $k$ distinct fibre components belonging to the $E_i$ meet pairwise. Their pairwise transversality follows from the already proved scheme-theoretic identity $E_i\cap E_j=C$. For $k\ge3$ this contradicts the tree configuration of a Du Val resolution.

Moreover, a nonconstant morphism from $\mathbb F_1$ to a curve factors through its ruling: its fibre class is the unique nef square-zero ray on $\mathbb F_1$. Its negative section therefore dominates the image curve. Once $F(C)$ is a point, all the $E_i$ must be point-centred over $Z$.

Thus a high shared-section cluster in a fixed crepant inventory cannot be manufactured solely by collecting curve-centred rational-base primes. Their generic ADE trees and their special point fibres have to be distinguished. The preceding cluster theorem remains an actual projective operation, but its role in this fixed-target accounting is on the point-centred side.

## Remaining global production requirement

All flops in (2) are over the fixed $Z$. They preserve every discrepancy-zero divisorial valuation, its image in $Z$, the corresponding Stein-base function field, and the class-group defect of $Z$. Hence they preserve the entire quantity

$$
R(F)=\operatorname{def}_{\rm Cl}(Z)+t_{\rm pt}+t_0
$$

from [the resolution-charge identity](wilson-contraction-charge.md). The exposure of a formerly nonprimitive divisor does not erase its contribution.

The final contraction $X_m\to Y$ changes the intermediate model and makes it singular. The other divisors can still intersect the contracted locus or fail to be primitive there. Replacing $Y$ by a smooth crepant resolution restores the omitted discrepancy-zero valuation; this is not a procedure that discards it from the original count. Likewise, a small contraction does not remove the non-Cartier term from the fixed endpoint.

The new general reduction is therefore exact but individual: every prime can be exposed, and its higher-intersection flop contributions consume the finite arithmetic irregularity in (3). To turn it into a count requires a common geometric operation controlling the zero-cost ordinary steps, the rational ADE curve inventory, and the point-centred inventory while retaining the endpoint defect. Neither $q(E)$ nor its sum over exceptional primes has been bounded here by an absolute constant or by the source middle Hodge number. The separate topology-carrier route can bound all of $h^{1,1}$ in terms of the unknown minimum volume; it does not supply that missing absolute input.
