# Removing mixed sheets through their source incidence

Date: 2026-10-28. Active baseline: `f2a94a1`. Status: a new section-ring reduction and actual ordinary-pair MMP contraction, with an effective-model consequence when the source incidence has no directed cycle; proofs below await separate mathematical review. Arbitrary intersections with the horizontal rigid divisor are allowed. No assertion that every incidence graph is acyclic is made.

## Result

Retain the prepared cubic construction of [mixed-sheet-repair.md](mixed-sheet-repair.md). In particular,

$$
\pi:W\to X,\qquad q:W\to Q,\qquad
K_W^{\Omega}=q^*C+Z,
\qquad C,Z\ge0,
$$

$$
\Lambda=\Delta-\frac13q_*Z,
\qquad \Gamma=\Lambda-C,
\qquad K_Q+\Lambda\sim_{\mathbf Q}C.
\tag{1}
$$

Here $X$ is the original smooth strict Calabi–Yau, $Q$ is smooth and rationally connected, the full support is simple normal crossing, and the actual trace functional has no divisorial common factor. The full pullback of $C$ is exceptional over $X$.

Write

$$
N=\Lambda^-=N_{\mathrm{in}}+N_{\mathrm{out}},
\qquad \widehat C=C+N_{\mathrm{in}},
\tag{2}
$$

where the internal part is supported in $C$. The external negative primes $D$ have exactly the mixed profiles

$$
(0,0,k),\ k>0,
\qquad\text{or}\qquad
(z_r,z_u)=(0,k),\ k\ge2.
\tag{3}
$$

Each has a distinguished exceptional, unramified, residue-degree-one sheet. Let $v_D$ be its normalized valuation of $F=\mathbf C(X)$ and let

$$
Z_D=\operatorname{cent}_X(v_D).
$$

It is a curve or a point. Define the **full source divisor trace** of $D$ by

$$
\boxed{T_D=\pi_*q^*D\ge0.}
\tag{4}
$$

This includes every represented source prime occurring in the full pullback, including primes whose centre on $Q$ has codimension at least two. It is independent of the chosen common resolution.

Form the finite directed graph with one vertex for each component of $N_{\mathrm{out}}$ and an arrow

$$
\boxed{D\longrightarrow D'\quad\Longleftrightarrow\quad
Z_D\subseteq\operatorname{Supp}T_{D'}.}
\tag{5}
$$

Self-arrows are included. Starting with the full vertex set $I_0$, successively remove every vertex having no outgoing arrow to a vertex still present:

$$
I_{a+1}=\{D\in I_a:\text{some arrow }D\to D'\text{ has }D'\in I_a\}.
\tag{6}
$$

This terminates in a finite set $I_\infty$. Equivalently, $I_\infty$ consists of vertices from which a directed cycle can be reached. It can contain vertices not themselves lying on a cycle. Put

$$
N_{\mathrm{ret}}=\sum_{D\in I_\infty}n_DD,
\qquad
N_{\mathrm{del}}=N_{\mathrm{out}}-N_{\mathrm{ret}},
\tag{7}
$$

where $n_D$ is the actual coefficient in $N$.

**Theorem A.** For every sufficiently divisible $m$, there is an equality of rational-section spaces under their natural inclusion:

$$
\boxed{
H^0\bigl(Q,m(C+N)\bigr)
=H^0\bigl(Q,m(\widehat C+N_{\mathrm{ret}})\bigr).
}
\tag{8}
$$

Consequently every component of $mN_{\mathrm{del}}$ occurs in the fixed divisor of $|m(C+N)|$ with at least its displayed coefficient. The ordinary good log MMP of the actual effective pair $(Q,\Lambda^+)$ contracts every component of $N_{\mathrm{del}}$.

This is an actual target operation in the unchanged source field. It does not require $C$ to be disjoint from the deleted components, does not replace $C$ by a numerically equivalent divisor, and does not omit higher-centre represented primes from (4).

**Theorem B.** If the graph (5) has no directed cycle, then

$$
\boxed{\kappa(Q,C+\Lambda^-)=0.}
\tag{9}
$$

The same ordinary-pair MMP produces a projective model $Q_0$ of the original cubic field with its actual canonical norm boundary satisfying

$$
\boxed{
\Gamma_0\ge0,\qquad
(Q_0,\Gamma_0)\text{ is }1/3\text{-lc},\qquad
3(K_{Q_0}+\Gamma_0)\sim0.
}
\tag{10}
$$

Thus acyclic source incidence supplies an effective-model sector allowing intersections with horizontal $C$. Finite-normalization canonicality and elimination of reverse zero components remain separate requirements. The source criteria in [reverse-branch-production.md](reverse-branch-production.md) or their later proved extensions may be combined with (10) only within their stated scopes.

**Theorem C.** The graph is supported at the actual source-pencil indeterminacy. With the three conjugate source forms normalized by $\Omega_1+\Omega_2+\Omega_3=0$, define

$$
u=\frac{(\Omega_2-\Omega_3)^2}{\Omega_1^2}\in F,
\qquad P=(u-1)_0\text{ on }X.
\tag{11}
$$

Then

$$
\boxed{\operatorname{Supp}T_D\subseteq\operatorname{Supp}P}
\tag{12}
$$

for every external negative $D$. Every arrow from $D$ forces $Z_D$ to lie in the indeterminacy locus of $u:X\dashrightarrow\mathbf P^1$. In particular, if that rational map is regular at the generic point of every $Z_D$, the graph is empty and (10) follows. Every vertex surviving (6) has its source centre in this actual base locus.

No connected-base hypothesis is needed for (11)–(12). No source flop or elementary modification resolving that base locus is asserted.

## Input and scope

The common-factor operation, the remaining profiles (3), and rigidity of $\widehat C$ are inherited from [cubic-effectivity-production.md](cubic-effectivity-production.md). The regular canonical-orbit morphism, the distinguished étale sheet along the whole of $D$, and the special-fibre identity

$$
F_*=6N+D_0+3D_{\ge1}
\tag{13}
$$

are the accepted preceding results of [mixed-sheet-repair.md](mixed-sheet-repair.md). They are not re-audited here.

The new step is the pole implication in the original smooth field $F$, using (4), followed by the finite removal procedure (6). Its MMP is the same ordinary effective klt-pair program used in the preceding note, under the accepted minimal-model and abundance inputs. It is not an MMP for the signed norm boundary.

The relative generic surface of the orbit pencil can remain of general type. Merely running its canonical model does not remove its big horizontal canonical divisor. Likewise, the already bounded nongeneral-type normal-closure branch is not counted as a new source sector here.

## The complete source trace

For a prime divisor $A\subset X$, the coefficient of $A$ in (4) is the value at $\operatorname{ord}_A$ of the Cartier divisor $D$ on $Q$. More explicitly, take the centre of this valuation on $Q$ and a local equation $d_D$ there. Then

$$
\operatorname{coeff}_A T_D=\operatorname{ord}_A(d_D).
\tag{14}
$$

A different local equation changes this by the valuation of a unit, which is zero. This description proves independence from the common resolution. The effective divisor is finite because it is the pushforward of the actual Cartier pullback on one projective common resolution.

If the centre of $A$ on $Q$ is a divisor, (14) is the usual ramification multiplicity of a represented normalization sheet. If its centre is a curve or point inside $D$, its positive value still appears in $T_D$. Those terms cannot be discarded when testing poles of a rational section.

For the rigid part, the full exceptional-pullback property gives

$$
\boxed{\pi_*q^*\widehat C=0.}
\tag{15}
$$

Indeed $\widehat C$ has the same support as $C$, so every component of its full pullback is exceptional over $X$. In particular, a source prime cannot have positive value on any component of that support.

If $h\in R=\mathbf C(Q)$ is a section of $m(C+N)$, pulling the divisor inequality to $W$ and pushing to $X$ gives the genuine source inequality

$$
\operatorname{div}_X(h)+m\sum_D n_DT_D\ge0,
\tag{16}
$$

where the sum is over external negative primes. Thus all source poles occur in the full traces (4). Equation (16) alone is not yet the graph argument: that argument also keeps track of which target primes are actual poles of this particular $h$.

## A pole must continue to another pole

For such a rational section $h$, define its external target pole set

$$
J(h)=\{D\subset\operatorname{Supp}N_{\mathrm{out}}:
\operatorname{ord}_D(h)<0\}.
\tag{17}
$$

**Pole implication.** Every $D\in J(h)$ has an outgoing arrow to some $D'\in J(h)$.

**Proof.** The distinguished sheet has ramification index one, so

$$
v_D(h)=\operatorname{ord}_D(h)<0.
\tag{18}
$$

If no source pole divisor of $h$ contained $Z_D$, then $h$ would be regular at the generic point of $Z_D$ on the normal smooth $X$. Every valuation centred there would have nonnegative value on it, contradicting (18). Therefore some prime source pole divisor $A$ contains $Z_D$.

Consider the actual polar divisor $(h)_\infty^Q$ on the smooth target. At the source valuation $\operatorname{ord}_A$, the inequality

$$
\operatorname{div}_Q(h)+(h)_\infty^Q\ge0
$$

shows that at least one target pole component $D'$ has positive Cartier value at $A$. All target poles lie in $\widehat C+N_{\mathrm{out}}$. By (15), a component of $\widehat C$ has value zero at every represented source prime. Hence $D'$ is an external negative component, and it is an actual pole of $h$; that is, $D'\in J(h)$.

Its positive Cartier value means $A\subset\operatorname{Supp}T_{D'}$. Since $Z_D\subset A$, this is precisely the arrow $D\to D'$. $\square$

The proof applies when $A$ lies over a higher target centre, because its value is still present in (14). It also allows arbitrary intersections between $C$, the external negative support, and the other boundary components.

## Removal and equality of section rings

No finite nonempty set with an outgoing edge at every vertex can be removed by the procedure (6). Equivalently, following outgoing edges inside such a finite set eventually repeats a vertex and reaches a directed cycle. The pole implication therefore gives

$$
\boxed{J(h)\subseteq I_\infty.}
\tag{19}
$$

For every deleted $D$, this says $\operatorname{ord}_D(h)\ge0$, improving its original allowed inequality $\operatorname{ord}_D(h)\ge-mn_D$. The inequalities at all other target primes are unchanged. Hence $h$ is a section of $m(\widehat C+N_{\mathrm{ret}})$. The reverse inclusion follows from the effective divisor inequality

$$
\widehat C+N_{\mathrm{ret}}\le C+N.
$$

This proves (8). It is an equality for the actual rational functions, not only equality of Iitaka dimensions. In particular,

$$
\boxed{
\kappa(Q,C+N)=\kappa(Q,\widehat C+N_{\mathrm{ret}}).
}
\tag{20}
$$

Writing an effective member as $m(C+N)+\operatorname{div}h$ shows that every deleted $D$ occurs with coefficient at least $mn_D$. Therefore the removed part is an actual asymptotic fixed divisor.

If the graph has no directed cycle, then $I_\infty$ is empty. By (15), any rational section of $m\widehat C$ has no pole on $X$ and is constant. Thus

$$
H^0(Q,m(C+N))=H^0(Q,m\widehat C)=\mathbf C
$$

for sufficiently divisible $m$, proving (9). The existence of a cycle is only a necessary possibility for nonconstant sections; it does not assert that any such section actually exists.

## An ordinary MMP contracts the removed part

The prepared effective pair $(Q,\Lambda^+)$ is $1/3$-lc and has pseudoeffective adjoint

$$
K_Q+\Lambda^+\sim_{\mathbf Q}C+N.
\tag{21}
$$

Run its accepted good log MMP to $(Q_0,\Lambda^+_0)$. The program extracts no target prime and preserves the adjoint section ring. Its endpoint adjoint is semiample.

Suppose a component $D$ of $N_{\mathrm{del}}$ survived as a prime $D_0$ on $Q_0$. The section correspondence preserves vanishing orders at retained prime valuations. The linear fixed-order bound $mn_D$ would therefore hold at $D_0$ for every sufficiently divisible adjoint multiple. This contradicts semiampleness, since a generated sufficiently divisible multiple has a section nonvanishing at the generic point of $D_0$. Thus every deleted prime is contracted.

This proves an actual target contraction even when $I_\infty$ is nonempty. More components may also contract; no assertion that (6) predicts the entire exceptional locus is made. Pushing (21) gives

$$
K_{Q_0}+\Lambda^+_0
\sim_{\mathbf Q}\widehat C_0+(N_{\mathrm{ret}})_0.
\tag{22}
$$

If the graph is acyclic, the adjoint has Kodaira dimension zero. Its semiample endpoint is rationally linearly trivial. The effective divisor on the right of (22) is then zero. Pushing

$$
\Gamma=\Lambda^+-(C+N)
$$

shows that the retained intrinsic norm divisor is $\Gamma_0=\Lambda^+_0\ge0$. Its discrepancies retain the $1/3$ lower bound, and the original cubic norm identity pushes forward to $3(K_{Q_0}+\Gamma_0)\sim0$. This proves (10).

The source field $F$, cubic subfield $R$, and the original source volume form are unchanged throughout. The finite normalization of $Q_0$ in $F$ is an actual projective finite model. Canonicality of that normalization is not inferred from the effective norm boundary.

## Every remaining centre lies in the source pencil base

Let $Y=\operatorname{Norm}_L(Q)$ and $H=\operatorname{Gal}(L/F)$, with $H$ fixing $\Omega_1$ and exchanging the other two forms. The accepted regular canonical-orbit morphism on $Y$ descends to an actual morphism

$$
u:V=Y/H=\operatorname{Norm}_F(Q)\longrightarrow\mathbf P^1.
\tag{23}
$$

Its rational function on the original source is (11). The polar orbit of the $S_3$ quotient has exactly two images in this $H$-quotient line: the distinguished point $u=\infty$, and the point $u=1$ from the other two labels.

For an external negative $D$, its distinguished degree-one sheet $E_D\simeq D$ lies over $u=\infty$. The residual orders give

$$
\boxed{
v_D(u)=
\begin{cases}
-2k,&(0,0,k),\\
-(2k+1),&(0,k).
\end{cases}}
\tag{24}
$$

In particular this value is strictly negative. The full inverse image of $D$ in $V$ lies in the two disjoint fibres $u=\infty$ and $u=1$.

Now let $A\subset X$ be any prime appearing in $T_D$. Its centre on $V$ lies in $p^{-1}(D)$. It cannot lie in the distinguished component $E_D$. The preceding sheet theorem makes $V$ smooth along $E_D$, and the original source form has positive order there. Every divisorial valuation centred there then has positive order on that form and hence source log discrepancy greater than one. But a represented prime $A\subset X$ has source log discrepancy one.

Therefore the centre of $A$ lies in the other fibre, $u=1$. The Cartier function $u-1$ has positive value at its valuation, so $A$ occurs in $(u-1)_0$ on $X$. This proves (12), including the higher-centre terms of the trace.

If $D\to D'$ is an arrow, then (12) gives $Z_D\subseteq P$. If the source rational map $u$ were regular at the generic point of $Z_D$, its value there would be $1$: a local parameter for $1\in\mathbf P^1$ vanishes along the prime of $P$ containing that centre. Every valuation centred there would then have $u$ a unit, contradicting (24).

Thus every outgoing arrow places its source centre in the actual indeterminacy locus. Every surviving vertex has an outgoing arrow to another surviving vertex, proving Theorem C. This uses the two values of the actual projective orbit coordinate; it does not assume that its fibres are connected or that a Stein-base coordinate has been chosen.

## Remaining production problem

The horizontal intersection problem is now reduced by an actual fixed-part removal. Components deleted by (6) contract in an ordinary effective-pair program, even when they meet $C$. Acyclic source incidence completes that program to an effective actual norm model.

The remaining set consists of negative components capable of reaching a directed source-incidence cycle. Their distinguished centres lie in the original source-pencil base locus, and their potential pole divisors lie in the opposite member $P=(u-1)_0$. This records the concrete interaction through which the horizontal exceptional support may allow new sections.

No theorem here excludes every such cycle, bounds its length or source multiplicity, or changes the field to eliminate it. A cycle by itself does not prove that $C+N$ is big. The exact residual adjoint question is

$$
\kappa(Q,\widehat C+N_{\mathrm{ret}}),
$$

with all complete source traces retained. Resolving the source-pencil base by arbitrary blowups is not a Calabi–Yau model change, and no universal source flop resolving it has been produced.

The kernel-line order obstruction remains accepted: changing a cubic order transfers conductor onto represented sheets while preserving its normalization. It supplies no deletion of the remaining cycles. The unrestricted Hodge-bound proposition is not resolved by this note.
