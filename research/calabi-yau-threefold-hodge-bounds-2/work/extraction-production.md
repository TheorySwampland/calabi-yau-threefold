# Producing a target with minimal extraction dimension

Date: 2026-10-28. Status: new general deduction with the complete argument below, pending separate mathematical review. The construction makes the Iitaka dimension of the full extraction image as small as any smooth birational target can make it. It does not prove that this minimum is less than three for every Calabi–Yau source, or bound the degree of a suitable map.

Let $X$ be a smooth projective threefold, let $L=\mathbf C(X)$, and let $K\subset L$ be a finite subextension with $[L:K]=e$. Fix a smooth projective model $S$ of $K$. The inclusion defines a dominant generically finite rational map $\phi:X\dashrightarrow S$. Write $p:Z\to S$ for the normalization of $S$ in $L$.

A divisorial valuation of $L$ is **represented on $X$** if its centre on $X$ is a prime divisor. Define

$$
E_S=\sum_{\substack{B\subset S\text{ prime}:\\
\text{some extension of }\operatorname{ord}_B\text{ to }L
\text{ is not represented on }X}}B.
\tag{1}
$$

Thus $E_S$ is the reduced image of every prime of $Z$ exceptional over $X$, including a component whose canonical norm coefficient is zero or positive. Its support is finite. Throughout, $\kappa(S,0)=0$.

## Main conclusion

There is a smooth projective birational target $S_*\to S$ such that

$$
\boxed{\kappa(S_*,E_{S_*})
=\min_{S'}\kappa(S',E_{S'}),}
\tag{2}
$$

where $S'$ ranges over all smooth projective models of the same field $K$. One can construct $S_*$ by extracting finitely many specified target valuations. In particular:

* Nonbigness of $E_S$ is preserved by every higher smooth target model, including a log resolution.
* The minimum in (2) is achieved, rather than merely approached through an unbounded search over target models.
* If $S$ is rationally connected, every target used in the construction remains rationally connected and the covering degree remains $e$.
* A target on which $X\dashrightarrow S$ contracts no prime divisor already attains the minimum. If $E_S$ is big on such a target, it is big on every smooth birational target of the same subfield.

The last statement is an obstruction to producing nonbigness by changing the target of a fixed rational map. Changing the subfield $K\subset L$ remains a separate option.

## Higher target model

Let $g:T\to S$ be a projective birational morphism between smooth projective targets. A prime divisor $Q$ exceptional for $g$ will be called **fully represented over $X$** if every extension of its valuation from $K$ to $L$ is represented on $X$. Let $R_g$ be the reduced sum of those exceptional primes. Then the exact support formula is

$$
\boxed{E_T=\widetilde E_S+\operatorname{Exc}(g)_{\rm red}-R_g.}
\tag{3}
$$

Indeed, over the strict transform of a prime of $S$ the relevant divisorial valuations of both function fields are unchanged. A new exceptional prime belongs to $E_T$ exactly when at least one extension is not represented on $X$. In particular,

$$
g_*E_T=E_S.
\tag{4}
$$

For every $m\ge0$, the prime-divisor test for rational sections gives

$$
H^0(T,mE_T)\hookrightarrow H^0(S,mE_S).
\tag{5}
$$

Only inequalities at the strict transforms of the primes of $S$ are needed for this inclusion. Hence

$$
\boxed{\kappa(T,E_T)\le\kappa(S,E_S).}
\tag{6}
$$

This applies to the full extraction support (1). It does not assert the same transformation rule for the coefficientwise negative part of a norm boundary.

For later use, put

$$
A_g=\widetilde E_S+\operatorname{Exc}(g)_{\rm red}.
$$

Then $\kappa(T,A_g)=\kappa(S,E_S)$. One inequality follows by pushforward as in (5). For the other, the support of $g^*E_S$ is contained in that of $A_g$, so $g^*E_S\le cA_g$ for some positive integer $c$. Pullback of sections and this inequality give the reverse Iitaka-dimension inequality. If $E_S=0$, both sides equal zero because $A_g$ is exceptional.

A slightly stronger useful conclusion is

$$
\boxed{\operatorname{Supp}(g^*E_S)\cap\operatorname{Supp}R_g=\varnothing
\quad\Longrightarrow\quad
\kappa(T,E_T)=\kappa(S,E_S).}
\tag{7}
$$

Thus a decrease in extraction dimension requires a fully represented exceptional target prime whose centre lies inside the previous extraction support. Merely blowing up that support without recovering all sheets cannot improve its Iitaka dimension.

## Source divisor saturation

There are only finitely many prime divisors of $X$ whose centres on $S$ have codimension at least two. To see this, resolve the rational map:

$$
W\xrightarrow{a}X,\qquad W\xrightarrow{h}S.
$$

Its Stein factorization is $W\xrightarrow{q}Z\xrightarrow{p}S$, with $q$ birational and $p$ finite. If a prime $D\subset X$ has a centre of codimension at least two on $S$, its strict transform on $W$ is a prime exceptional for $q$. A birational morphism has only finitely many exceptional prime divisors, proving the assertion.

For each such $D$, restrict $\operatorname{ord}_D$ to $K$ and divide by the positive generator of its value group. This gives a normalized divisorial valuation $v_D$ of $K$: finite extensions preserve the rational rank and give an algebraic extension of residue fields, so its residue transcendence degree is two. Extract the finite collection of valuations $v_D$ on a projective birational target and resolve it. Call the resulting smooth projective target $S_*\to S$.

The resulting map satisfies the global condition

$$
\boxed{\text{every prime divisor of }X
\text{ has a divisorial centre on }S_*.}
\tag{8}
$$

Each previously contracted source prime has acquired its chosen target divisor. Each previously noncontracted source prime still has the strict transform of its old target divisor. Resolving the target preserves these divisorial centres.

If $g:T\to S_*$ is any higher smooth model, every extension to $L$ of a $g$-exceptional prime is exceptional over $X$. Otherwise that extension would be a prime $D\subset X$ whose centre on $S_*$ is contained in the codimension-at-least-two centre of the exceptional target valuation, contradicting (8). Therefore $R_g=0$ in (3), and

$$
E_T=\widetilde E_{S_*}+\operatorname{Exc}(g)_{\rm red},
\qquad
\boxed{\kappa(T,E_T)=\kappa(S_*,E_{S_*}).}
\tag{9}
$$

Now take any other smooth projective model $S'$ of $K$ and a smooth common resolution $T$ of $S_*\dashrightarrow S'$. Applying (9) over $S_*$ and (6) over $S'$ gives

$$
\kappa(S_*,E_{S_*})=\kappa(T,E_T)\le\kappa(S',E_{S'}).
$$

This proves (2). Two targets satisfying (8) therefore give the same value. Denote it by

$$
\kappa_{\rm exc}(X/K):=\kappa(S_*,E_{S_*})\in\{0,1,2,3\}.
\tag{10}
$$

This invariant is attached to the inclusion of function fields and the source's set of represented prime valuations. In particular it is unchanged by smooth Calabi–Yau flops, which preserve that set. It is not claimed to be invariant under arbitrary changes of $K$ or under replacing $X$ by a blowup.

## A smaller sufficient extraction list

For minimizing $\kappa(E)$ alone, full condition (8) is stronger than necessary. Consider the finite set

$$
\mathcal R_S=
\left\{v:\begin{array}{l}
v\text{ is divisorial and exceptional over }S,\\
\text{every extension of }v\text{ to }L
\text{ is represented on }X
\end{array}\right\}.
\tag{11}
$$

It is finite because every member is the restriction of one of the finitely many source primes contracted by $X\dashrightarrow S$.

Extract all valuations in $\mathcal R_S$ and take a smooth projective resolution $S^\dagger\to S$. Every exceptional target valuation over $S^\dagger$ has at least one extension not represented on $X$. A fully represented one would have been in (11) and hence already be a divisor on $S^\dagger$. Formula (3) consequently has $R_g=0$ for every further $g:T\to S^\dagger$.

The same common-resolution argument proves

$$
\boxed{\kappa(S^\dagger,E_{S^\dagger})=\kappa_{\rm exc}(X/K).}
\tag{12}
$$

One need not decide which candidate extraction is locally beneficial or choose an order that decreases the Iitaka dimension at every step. Extracting the entire finite list reaches the minimum. Extra exceptional divisors introduced to make the target smooth do not obstruct this conclusion.

The stronger construction (8) remains useful for arguments that need **every** extension of a target-exceptional valuation to be exceptional over $X$, rather than merely at least one extension. The normal-closure comparison discussed by the companion route uses this stronger condition.

## Finite list from a log smooth norm boundary

Now impose the strict Calabi–Yau hypotheses on $X$, and let $\Gamma$ be the canonical norm sub-boundary defined in [volume-reduction.md](volume-reduction.md#norm-coefficient-and-discrepancy). Suppose $\operatorname{Supp}\Gamma$ is simple normal crossing on $S$. The inherited norm formula gives, for every normalized divisorial valuation $v$ of $K$,

$$
A_{S,\Gamma}(v)=\frac1e\sum_{w\mid v}f_wA_X(w),
\qquad
\gamma_B\le1-\frac1e
\quad(B\subset S).
\tag{13}
$$

For a fully represented valuation $v\in\mathcal R_S$, all $A_X(w)=1$. As $\sum r_wf_w=e$, we obtain

$$
\boxed{0<A_{S,\Gamma}(v)=\frac1e\sum_{w\mid v}f_w\le1.}
\tag{14}
$$

This restricts (11) to an explicit finite collection of toroidal valuations.

**Proposition.** Each $v\in\mathcal R_S$ is monomial at a codimension-$c$ stratum of $\operatorname{Supp}\Gamma^+$, with $c=2$ or $3$. If the components through that stratum have coefficients $\gamma_1,\ldots,\gamma_c$, then its primitive positive integral weights $w_1,\ldots,w_c$ satisfy

$$
\boxed{\sum_{i=1}^c w_i(1-\gamma_i)\le1,
\qquad
\sum_{i=1}^c w_i\le e.}
\tag{15}
$$

In particular, $\sum_i\gamma_i\ge c-1$. If $s_c$ denotes the number of irreducible codimension-$c$ strata of $\operatorname{Supp}\Gamma^+$, the number of candidates is at most

$$
\boxed{s_2\binom e2+s_3\binom e3.}
\tag{16}
$$

This is a finite bound for the actual log smooth pair. The stratum counts are not bounded uniformly across the unrestricted source class.

**Proof.** Let $D=\operatorname{Supp}\Gamma$ with reduced coefficients, let $r_D(v)$ be the monomial retraction, and let $w_i=v(D_i)$ for the components containing the centre. Smoothness gives an integer $A_S(v)$, while $A_S(r_D(v))=\sum_iw_i$ is also integral. The monomial-retraction theorem says

$$
q:=A_S(v)-\sum_iw_i\ge0,
\qquad q=0\Longleftrightarrow v\text{ is monomial relative to }D.
\tag{17}
$$

This is [Jonsson–Mustaţă, *Valuations and asymptotic invariants for sequences of ideals*, Proposition 5.1 and Corollary 5.4](https://aif.centre-mersenne.org/article/AIF_2012__62_6_2145_0.pdf), applied to the smooth target. The retraction has the same values on the components of $\Gamma$. Thus

$$
A_{S,\Gamma}(v)=q+\sum_iw_i(1-\gamma_i).
\tag{18}
$$

If the centre is in $D$ and $v$ is not monomial, then $q\ge1$ and the remaining sum is positive because every $\gamma_i<1$. This contradicts (14). If the centre is outside $D$, an exceptional valuation has $A_S(v)\ge2$, also contradicting (14). Hence $v$ is monomial, and its centre is the associated stratum. Its exceptional nature gives $c\ge2$.

If any coefficient $\gamma_i\le0$, its summand in (18) is at least one, while at least one other summand is positive. This again contradicts (14). Therefore all coefficients are positive, and (18) becomes the first inequality in (15). Since $1-\gamma_i\ge1/e$, the second follows. Normalization of the divisorial valuation makes the positive integral weight vector primitive.

There are $\binom ec$ positive integral ordered $c$-tuples with sum at most $e$, before imposing primitivity or the stronger coefficient inequality. A stratum and a weight vector determine one monomial valuation. Summing over codimension two and three proves (16). $\square$

The discrepancy inequality is only a candidate test. A low-discrepancy valuation may still have mixed represented and exceptional sheets, so all extensions must be tested before it is put in $\mathcal R_S$. Once those tests are made, (12) supplies the minimizing target.

## Obstruction to target repair

Several consequences follow without constructing any new Calabi–Yau example.

### No contracted source divisor

If every source prime already has divisorial centre on $S$, then $\kappa(S,E_S)=\kappa_{\rm exc}(X/K)$. In particular, if $E_S$ is big, every smooth birational target of the same subfield has big extraction support. A minimal degree choice of rational map does not, by itself, establish that this condition is avoided or that $E_S$ is nonbig.

### Nonpositive norm coefficient

Suppose $\operatorname{Supp}\Gamma\cup\operatorname{Supp}E_S$ is simple normal crossing and each component of $E_S$ has norm coefficient at most zero. Then no fully represented valuation can have centre contained in $E_S$. To apply the preceding proof, include the zero-coefficient components of $E_S$ in the retraction divisor. A centre contained in $E_S$ would give either a nonmonomial positive integral excess or a monomial term of size at least one together with another positive term; either contradicts (14).

Therefore the condition in (7) holds on every higher target, and the common-resolution argument gives

$$
\kappa(S,E_S)=\kappa_{\rm exc}(X/K).
\tag{19}
$$

In this log smooth situation, a big extraction divisor whose coefficients are all nonpositive cannot be made nonbig by further resolving or by choosing another smooth birational target. Any successful target repair in a more general situation must use fully represented valuations over the positive boundary strata described in (15).

### Picard number one target

If $\rho(S)=1$, every nonzero effective divisor on the smooth projective $S$ is big. Thus

$$
E_S\text{ nonbig}\quad\Longleftrightarrow\quad E_S=0.
\tag{20}
$$

In particular, a map to $\mathbf P^3$ with nonzero extraction support and no contracted source prime cannot be repaired by a birational target change. This identifies an obstruction for general projection methods without asserting that any particular projection is minimal.

If also $\rho(X)=1$ and $S=\mathbf P^3$, then $E_S=0$ returns the inherited [divisorial base criterion](../../calabi-yau-threefold-hodge-bounds/work/rational-map-divisorial-base-criterion.md): the map becomes a morphism after smooth flops. A smooth projective Picard-one Calabi–Yau has no flop, so it is already a morphism from $X$. Its pullback $H=\phi^*\mathcal O_{\mathbf P^3}(1)$ is nef and big and, at Picard number one, ample. Hence

$$
\deg\phi=H^3\ge\mu_{\rm amp}(X).
\tag{21}
$$

Thus this particular route through a Picard-one target is already asking for an ample-volume bound. The full extraction criterion permits higher-rank targets and is not reduced to (21).

## Use in the Hodge bound

The [full extraction-support theorem](extraction-support-bound.md) uses nonbigness of $E_S$, bounded degree, and rational connectedness of the target. It completes the positive norm boundary by a small multiple of $E_S$ before applying the supplied MMP and abundance theorems. The present result supplies its target-model preparation:

1. Starting with the field inclusion $K\subset\mathbf C(X)$, extract the finite list (11), or use full source divisor saturation (8).
2. The resulting target has extraction dimension exactly $\kappa_{\rm exc}(X/K)$.
3. Resolve the union of the actual norm boundary and full extraction support. By (6), this preserves nonbigness whenever $\kappa_{\rm exc}(X/K)<3$; degree and rational connectedness are unchanged.
4. Apply the full extraction-support theorem on that actual log smooth target.

The unresolved production requirement is consequently intrinsic: find a rationally connected subfield of uniformly bounded extension degree with $\kappa_{\rm exc}(X/K)<3$, or prove a different boundedness alternative when this invariant equals three. No open-ended optimization of smooth birational target models is needed for a fixed subfield. The argument does not establish the required subfield or rule out the value three.

The companion [normal-closure comparison](non-general-type-normal-closure.md#comparison-with-the-intrinsic-extraction-support) gives a sufficient field-theoretic condition. If $\widehat L$ is the normal closure of $L/K$ and $Y$ is a smooth projective model of $\widehat L$, it proves

$$
\kappa_{\rm exc}(X/K)\le\kappa(Y).
$$

Its full-pullback argument uses the global saturation condition (8), including target centres of codimension at least two. Thus a normal closure of Kodaira dimension at most two forces the nonbig intrinsic extraction branch. The case where every candidate bounded-degree subfield has a general-type normal closure and intrinsic extraction dimension three remains outside these conclusions.
