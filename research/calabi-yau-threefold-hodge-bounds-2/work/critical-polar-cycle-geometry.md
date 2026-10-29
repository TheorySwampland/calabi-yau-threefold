# The represented companion of a critical polar cycle

Date: 2026-10-28. Focused batch baseline: `f74f431`. Status: one new companion construction and source MMP alternative, with the proof below awaiting separate mathematical review. Normality and rational singularities of the actual represented companion are explicit hypotheses. The full source trace is retained and is not replaced by its generic companion.

## Result

Retain the actual non-Galois cubic field, original smooth strict Calabi–Yau $X$, and source orbit function of [cubic-cycle-production.md](cubic-cycle-production.md):

$$
u=\frac{s^2}{b},\qquad y^2=b,\qquad
B=(b=0)\text{ reduced},\qquad
P_\infty=(u)_\infty,\quad P_1=(u-1)_0.
\tag{1}
$$

Assume $(X,2P_\infty/3)$ is log canonical. Let $D$ be a vertex on a surviving directed cycle of the original full source-incidence graph. The accepted critical-row calculation gives a distinguished ordinary curve-blowup valuation $v_C$ with

$$
\boxed{
A_X(v_C)=2,\quad
v_C(P_\infty)=3,\quad
v_C(u)=-2,\quad
v_C(P_1)=1.
}
\tag{2}
$$

Its cubic profile is identity inertia $(0,0,1)$. Assume its curve centre $C$ is smooth projective.

**Companion theorem.** Exactly one cancelled branch component contains the generic point of $C$. It is generically smooth there, $\operatorname{ord}_C s=1$, and

$$
\boxed{\operatorname{ord}_C B=4.}
\tag{3}
$$

Suppose in addition that the full transverse quartic tangent form of $B$ is squarefree at the generic point of $C$. Then the residue of the quadratic normal closure above $v_C$ is the function field of a genus-one curve over $\mathbf C(C)$ with a rational point. Its relatively minimal smooth projective elliptic surface will be denoted

$$
f:S\longrightarrow C.
$$

There is a unique other cubic normalization prime over $D$, with residue degree two and source discrepancy one. It is therefore an actual represented prime divisor $P\subset X$, and

$$
\boxed{\mathbf C(P)=\mathbf C(S),\qquad \kappa(S)\le1.}
\tag{4}
$$

If this actual $P$ is normal with rational singularities, the following source operation is produced.

* If $\kappa(S)\in\{0,1\}$, a finite sequence of smooth Calabi–Yau flops gives an actual nontrivial fibration of a smooth Calabi–Yau model. The source belongs to the inherited uniformly Hodge-bounded fibred sector.
* If $\kappa(S)=-\infty$, a directed source MMP gives smooth Calabi–Yau flops followed by a projective crepant divisorial contraction of the transform of $P$.

In particular, outside the fibred bounded sector, the normal-rational companion hypothesis forces

$$
\boxed{
C\simeq\mathbf P^1,\qquad
0\le\chi(\mathcal O_S)\le1,\qquad
\deg\Delta_{S,\min}\le12.
}
\tag{5}
$$

This bounds the minimal elliptic residue, not its raw nonminimal collision data or all divisors on a resolution. At Picard number one, an actual normal-rational companion satisfying (4) is impossible: an effective prime is ample, whereas the theorem proves that $P$ is not big.

Finite tangent collisions away from the generic point of $C$ are allowed in this result. The full quartic being generically squarefree and the actual companion being normal with rational singularities are not consequences of the moving-polar log-canonical hypothesis.

## Input and scope

The critical-cycle identities (2), complete source traces, and ordinary-pair MMP framework are accepted from [cubic-cycle-production.md](cubic-cycle-production.md) and [horizontal-sheet-production.md](horizontal-sheet-production.md). The actual global section $s$ in (1) comes from the canonical standard representation as recorded in [reverse-branch-production.md](reverse-branch-production.md).

The elliptic-surface canonical bundle formula used below is the same input as in [contact-degeneration-production.md](contact-degeneration-production.md): [Schütt–Shioda, *Elliptic Surfaces*, Theorem 6.8 and §6.7](https://arxiv.org/pdf/0907.0298). The present companion has contact order one at the critical centre; it is not assumed to be a reverse type-B cubic-contact companion. Thus the earlier contact theorem's different residue bound is not being applied outside its hypotheses.

The new operation uses the actual represented divisor on the original source. It does not assume that a local normal bundle already has a projective isolated flop.

## The cancelled branch is forced to be simple

Let $S_s=\operatorname{div}(s)$ and let $G$ be the reduced sum of branch components on which $s$ vanishes. The branch is reduced, so

$$
B=G+P_\infty,\qquad
S_s=G+S',\qquad S'\ge0.
$$

The zero divisor $P_0=(u)_0$ is therefore

$$
\boxed{P_0=2S_s-G=G+2S'.}
\tag{6}
$$

Equation (2) gives

$$
v_C(P_0)=v_C(P_\infty)+v_C(u)=1.
$$

Since both divisors on the right of (6) are effective and integral,

$$
v_C(G)=1,\qquad v_C(S')=0.
\tag{7}
$$

Thus only one prime component of $G$ contains $C$, with generic normal order one. It is smooth at the generic point of $C$. Also $v_C(S_s)=1$, and $v_C(B)=1+3=4$, proving (3).

Near that generic point, choose a local equation $g$ of the cancelled branch component. After trivializing the line bundles, one can write

$$
b=g\beta,\qquad s=g\sigma,
\qquad \sigma\text{ a unit along the generic }C,
\qquad \operatorname{ord}_C\beta=3.
\tag{8}
$$

Consequently

$$
u=\frac{g\sigma^2}{\beta},\qquad
P_1\text{ has local equation }g\sigma^2-\beta.
\tag{9}
$$

The opposite pencil member is generically smooth along $C$ and has the same first normal direction as the cancelled component. Neither this calculation nor the reduced moving polar boundary guarantees that the cancelled direction differs from the three moving-polar directions. The squarefree full quartic in the theorem is the additional condition that supplies the elliptic residue.

## The generic residue has a section

Blow up the smooth curve $C$. At the generic point of its exceptional divisor, the source valuation has residue field

$$
K_C(z),\qquad K_C=\mathbf C(C).
$$

Divide the double-cover equation by the fourth exceptional power. Since the full branch has even order four, the quadratic extension is unramified at the exceptional valuation and has residue extension

$$
K_C(z)\bigl(\sqrt{b_4(z)}\bigr),
\tag{10}
$$

where $b_4$ is the homogeneous normal quartic. The squarefree hypothesis makes its smooth projective curve a genus-one double cover of $\mathbf P^1_{K_C}$.

The factor $g$ in (8) supplies a linear factor of $b_4$ defined over $K_C$. Its point on the normal projective line is rational over that field, and the unique ramification point above it is rational as well. Therefore this genus-one curve has a rational point and is an elliptic curve over $K_C$.

Its relatively minimal smooth elliptic surface $S\to C$ has a section. The construction allows arbitrary finite degeneration of the normal quartic; minimal resolution and relative minimalization are taken for this actual residue function field.

## The elliptic residue is represented on the source

Let $w$ be the valuation of the full normal closure above $v_C$. Inertia is trivial, because the target profile is identity. The residue extension in (10) has degree two, while the distinguished cubic sheet over $D$ has residue degree one. Hence the decomposition group at $w$ is exactly the source stabilizer $H\simeq C_2$.

Its action on the three cubic sheets has one fixed letter and one orbit of length two. The latter gives one other cubic prime over $D$, with residue degree two. The accepted residual profile $(0,0,1)$ makes its source discrepancy one, so its valuation is a prime divisor on the original smooth $X$.

Call that prime $P$. Its residue field is the entire degree-two field in (10), which proves (4). In particular $P$ is birational to an elliptic surface, even though its own scheme structure can be nonnormal or have nonrational singularities.

The full trace has the form

$$
\boxed{T_D=P+T_D^{\mathrm{higher}},\qquad
T_D^{\mathrm{higher}}\ge0.}
\tag{11}
$$

The coefficient of $P$ is one because the cubic target valuation is unramified. Every component of the second term is a represented source prime with higher-codimension target centre. Those components are not discarded in any pole argument, and (11) is not replaced by $T_D=P$.

## A normal small-Kodaira divisor gives a source operation

We prove the general source lemma needed for the actual $P$.

**Lemma.** Let $P\subset X$ be an actual prime divisor, normal with rational singularities, and suppose a smooth projective model of $P$ has Kodaira dimension at most one. Then $P$ is not big. If its Kodaira dimension is nonnegative, a smooth Calabi–Yau flop model of $X$ is fibred. If it is $-\infty$, a directed source MMP gives smooth Calabi–Yau flops followed by a projective crepant contraction of $P$.

**Proof.** The divisor $P$ is Cartier in smooth $X$, so adjunction makes it Gorenstein and gives

$$
\omega_P\simeq\mathcal O_P(P).
\tag{12}
$$

Rational singularities give canonical pushforward from a resolution. A local generator of the invertible canonical sheaf therefore pulls back regularly, so all canonical discrepancies are nonnegative. Thus $P$ is canonical and its plurigenera agree with those of a smooth model.

The exact restriction sequences

$$
0\longrightarrow\mathcal O_X((m-1)P)
\longrightarrow\mathcal O_X(mP)
\longrightarrow\mathcal O_P(mK_P)
\longrightarrow0
$$

give

$$
\boxed{
h^0(X,mP)\le1+\sum_{j=1}^m h^0(P,jK_P).
}
\tag{13}
$$

The right side is $O(m^2)$ when $\kappa(P)\le1$. Thus $P$ is not big. When $\kappa(P)=-\infty$, every summand vanishes and $h^0(X,mP)=1$ for all $m$.

Choose a sufficiently small rational $\epsilon>0$ so that $(X,\epsilon P)$ is klt, and run its accepted good minimal-model program. Its negative extremal curves are $P$-negative because $K_X\sim0$. A divisorial contraction of a prime other than $P$ would have a general contracted curve outside $P$, whose intersection with the effective Cartier divisor $P$ is nonnegative. Therefore only $P$ can be contracted divisorially; preceding steps are the directed smooth Calabi–Yau flops.

A crepant exceptional prime on a smooth Calabi–Yau threefold is uniruled. This is the usual divisorial-contraction geometry: on its positive-dimensional contraction fibres the exceptional divisor is anti-ample, and adjunction gives the corresponding negative canonical class. Hence when $\kappa(P)\ge0$, its birational transform cannot be that exceptional prime.

In that case the program consists of flops and ends with a nonzero nef transform $P^+$. Log abundance makes it semiample. Its Iitaka dimension is at most two by (13) and invariance of the directed adjoint ring. It cannot have dimension zero: a nonzero effective semiample divisor of Iitaka dimension zero would be rationally linearly trivial on a projective variety. It therefore gives an actual fibration of the smooth Calabi–Yau flop model onto a base of dimension one or two. When $\kappa(P)=0$, (13) gives base dimension one.

When $\kappa(P)=-\infty$, the adjoint ring has dimension zero. A program consisting only of flops would leave a nonzero nef semiample transform with that same dimension, the same contradiction. A divisorial contraction of $P$ must therefore occur. It is projective by the MMP and crepant for $K_X$. The target has a Cartier canonical divisor zero, supplied by the descended source volume form, and canonical singularities since that form pulls back regularly to the smooth source.

This proves the lemma. $\square$

The nonnegative branch gives the inherited uniformly Hodge-bounded fibred class. The ruled branch supplies an actual source operation; no uniform Hodge bound is inferred from that single contraction alone.

## The residue left outside the fibred sector

For the relatively minimal elliptic surface with section, write $\mathcal L$ for its fundamental line bundle. The characteristic-zero canonical bundle and discriminant formulas give

$$
K_S\sim f^*(K_C+\mathcal L),\qquad
\deg\mathcal L=\chi(\mathcal O_S)\ge0,
\qquad
\deg\Delta_{S,\min}=12\chi(\mathcal O_S).
\tag{14}
$$

There are no multiple fibres because the surface has a section. If $2g(C)-2+\chi(\mathcal O_S)>0$, then $\kappa(S)=1$. The zero-degree cases have Kodaira dimension zero. Thus a negative Kodaira dimension requires $g(C)=0$ and $\chi(\mathcal O_S)\le1$.

Apply the source lemma under the actual normal-rational companion hypothesis. Unless the original source is in its fibred bounded branch, the elliptic residue must have negative Kodaira dimension, proving (5), and its represented companion undergoes the produced crepant contraction.

At Picard number one, any nonzero effective prime on the smooth projective source is ample. Equation (13) excludes that possibility here. Thus a critical ordinary-quartic vertex in that source class necessarily has a companion which is nonnormal or has a nonrational singularity.

## Retained gate

This note produces the elliptic companion from the actual critical valuation and then an actual source operation under the normal-rational hypothesis. It does not infer that hypothesis from the generic residue field. It also does not turn a generically nonordinary quartic tangent into a squarefree one.

In the contraction branch, the higher-centre divisor $T_D^{\mathrm{higher}}$ in (11), other cycle vertices, and cancelled-branch defects remain. Contracting the displayed companion alone is not claimed to remove the entire target negative component or produce an effective norm boundary. The minimal discriminant bound does not bound raw nonminimal collision multiplicities or the number of such companions.

No target blowup is being used as an Iitaka-dimension decrease, and no projective isolated flop is assumed from local normal data. The source program supplies the stated flops and contraction, while the nonnegative surface-Kodaira branch supplies a genuine bounded source sector. The unrestricted Hodge-bound proposition remains unresolved.
