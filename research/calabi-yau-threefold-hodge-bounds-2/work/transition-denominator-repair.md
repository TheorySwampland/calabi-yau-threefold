# Integral movable extraction without clearing the denominator

Date: 2026-10-28. Status: a new uniform volume comparison and an actual integral movable-class construction, deduced below from Birkar's birationality theorem and the accepted rational-transfer construction; pending separate mathematical review. The unrestricted Hodge-bound proposition remains unresolved.

The denominator in the rational singular-transition polarization need not be bounded to control source minimum volume. The produced target polarization is an **integral Weil divisor**, even when its pullback is only rational. A universal multiple of its Weil linear system is birational. Its rounded pullback, after removal of the fixed divisor, is an actual integral movable-big class in the original source field.

There is consequently a universal constant $C_3$ such that every transition covered by the existing rational-transfer theorem satisfies

$$
\boxed{\mu(X)\le C_3\mu(W).}
\tag{1}
$$

This replaces the uncontrolled factor $d^3$ in the preceding comparison. It does not assert that the original rational divisor has bounded Cartier index, or that its exact Chern pairing is retained by the new integral class.

## Uniform birationality input

Fix an integer $m_3$ supplied by [Birkar, *Geometry of polarised varieties*, arXiv:2006.11238v2, 19 September 2022, Theorem 1.1, printed p. 3](https://arxiv.org/pdf/2006.11238). We use that theorem with dimension three, $\epsilon=1$, and its auxiliary pseudo-effective integral divisor equal to zero. Its hypotheses and conclusion specialize as follows:

* $Y$ is a projective canonical threefold;
* $A$ is a nef and big integral Weil divisor which is $\mathbf Q$-Cartier;
* $A-K_Y$ is pseudo-effective;
* then $|m_3A|$ defines a birational map.

Canonical singularities are $1$-lc in the log-discrepancy convention of the theorem. For $K_Y\sim0$, the last positivity condition is automatic. The theorem is about integral divisors and explicitly allows Weil polarizations; it does not impose a Cartier-index bound or require $m_3A$ to be Cartier. The abstract and §1 distinguish this setting from Cartier polarizations.

Set

$$
C_3=m_3^3.
\tag{2}
$$

This is one universal constant, independent of the variety, its volume, Picard number, exceptional inventory, and the Cartier index of $A$. A numerical value of $m_3$ is not extracted here. The new statement is a linear comparison with a universal constant, rather than an unspecified function of endpoint volume.

## Original-field movable extraction

**Theorem.** Let $g:X\to Y$ be a projective crepant resolution from a smooth strict projective Calabi–Yau threefold to a projective canonical threefold with $K_Y\sim0$. Let $A$ be an integral Weil $\mathbf Q$-Cartier nef-big divisor on $Y$, and put $P=g^*A$. There is an integral movable-big divisor $M$ on $X$ such that

$$
|M|\text{ defines a birational map},
\qquad
M\le m_3P,
\qquad
\boxed{\operatorname{vol}_X(M)\le m_3^3A^3.}
\tag{3}
$$

In particular, the source minimum positive integral movable volume satisfies

$$
\boxed{\mu(X)\le C_3A^3.}
\tag{4}
$$

No nonfibred or section-atomicity hypothesis is needed for this theorem.

**Proof.** First, for every integer $m\ge0$ there is an equality of divisorial sheaves

$$
\boxed{
g_*\mathcal O_X\bigl(\lfloor mP\rfloor\bigr)
=\mathcal O_Y(mA).
}
\tag{5}
$$

Here $\mathcal O_Y(mA)$ is the rank-one reflexive sheaf defined by the integral Weil divisor $mA$. To prove (5), work with rational functions in the common field

$$
\mathbf C(X)=\mathbf C(Y).
$$

A rational function $s$ is a section on the right over an open set precisely when $\operatorname{div}_Y(s)+mA\ge0$. This divisor is effective and $\mathbf Q$-Cartier, so its pullback is effective:

$$
\operatorname{div}_X(s)+mP\ge0.
$$

Since the coefficients of $\operatorname{div}_X(s)$ are integers, the latter inequality is equivalent to

$$
\operatorname{div}_X(s)+\lfloor mP\rfloor\ge0.
$$

Conversely, pushing that inequality to $Y$ recovers the section condition on $Y$, because $A$ has integral coefficients and the nonexceptional coefficients of $P$ equal those of $A$. This proves (5), including its assertion about the actual sections and their ratios. No Cartier multiple has been chosen in this argument.

Apply (5) with $m=m_3$. On the smooth $X$, the integral divisor

$$
L_X=\lfloor m_3P\rfloor
$$

is Cartier. Birkar's theorem and (5) say that its complete linear system defines the birational map obtained from $|m_3A|$ by composing with $g$. Let $F\ge0$ be its fixed divisorial part, and set

$$
M=L_X-F.
\tag{6}
$$

The divisor $F$ is integral. Removing it preserves the section space up to multiplication by its canonical section and preserves every rational section ratio. Thus $|M|$ has no fixed divisor and still defines a birational map. In particular $M$ is big and movable. Moreover,

$$
m_3P-M=\{m_3P\}+F\ge0.
\tag{7}
$$

Monotonicity and homogeneity of volume now give

$$
\operatorname{vol}_X(M)
\le\operatorname{vol}_X(m_3P)
=m_3^3P^3
=m_3^3A^3,
$$

because $P$ is nef and big. This proves (3).

Finally, $M$ is an actual integral movable divisor on the original smooth source model. It has a nef model obtained by projective threefold flops; its volume is unchanged because those small modifications preserve its section ring. The source minimum therefore applies directly and gives (4). Neither a finite cover, a different function field, nor a minimum on an unrelated target has entered the argument. ∎

The theorem genuinely uses integrality of $A$ on $Y$. An arbitrary rational nef divisor $P$ on a smooth source is insufficient: its pushforward may have arbitrarily small positive rational coefficients, and Birkar's integral-Weil hypothesis would then be absent. The preceding rational-transfer construction supplies the needed integral Weil divisor before pullback.

## Singular-transition consequence

Consider an actual projective small transition

$$
X\longrightarrow Y\rightsquigarrow W
\tag{8}
$$

in the scope of [the accepted rational-transfer theorem](singular-polarization-comparison.md): isolated terminal Gorenstein central model with smooth projective small resolution, and a projective smoothing with smooth total space. The endpoint polarization may be nef only on a smooth projective flop model of $W$.

That theorem constructs a smooth flop model $X'$ of $X$, a projective canonical Gorenstein $K$-trivial model $Y'$, and an **integral Weil**, $\mathbf Q$-Cartier nef-big divisor $A$ on $Y'$ with

$$
g:X'\longrightarrow Y',
\qquad (g^*A)^3=v,
$$

where $v$ is the chosen endpoint nef volume. Apply the extraction theorem to this very model and divisor. Since $X'$ is obtained from $X$ by flops,

$$
\mu(X)=\mu(X')\le C_3v.
\tag{9}
$$

Taking an actual endpoint minimum gives (1). If the transition itself is induced by a source-minimizing polarization, its inherited endpoint candidate also gives $\mu(W)\le\mu(X)$. Hence

$$
\boxed{
\mu(W)\le\mu(X)\le C_3\mu(W).
}
\tag{10}
$$

Every actual projective nodal full transition has a transverse smooth-total representative with the same endpoint numerical spectrum, by the [existing nodal-representative corollary](singular-polarization-comparison.md#nodal-smoothing-representative). Thus (9)–(10) apply to that entire class. No universal smooth-total replacement is asserted for nonnodal cDV transitions.

This construction also covers the fixed-divisorial specialization that was outside the earlier bound $\mu(X)\le v+\lfloor c'/2\rfloor^3$. The new integral class need not be the original specialization, and its second-Chern pairing is not claimed to equal $c'$. The bound instead uses the actual integral Weil class on the produced canonical model and the original source minimum.

## Relation to the full Hodge estimate

Write $K_*=36\,243\,581\,184$. In the recorded high-volume residual source sector, the accepted full-Hodge estimate is

$$
s(X)<K_*\mu(X)^{3/4}.
$$

For an actual transition covered above, (1) gives the concrete one-step consequence

$$
\boxed{s(X)<K_*m_3^{9/4}\mu(W)^{3/4}.}
\tag{11}
$$

The bounded alternatives retain their earlier statements. This is not an absolute Hodge bound, since no universal endpoint or upper bound for $\mu(W)$ is produced by (8). Nor is a uniform bound on the length of arbitrary transition chains supplied here. The improvement is that a single actual transition carries a universal linear minimum-volume comparison without a Cartier denominator or a movability assumption on direct specialization.

## Exact Cartier transfer remains a separate question

The companion [Cartier-extension note](transition-cartier-extension.md) locates the remaining failure of exact integral transfer: its fractional corrections are point-centred, over finitely many non-lci points of the final fourfold total space. Curve-centred crepant divisors contribute no denominator. Lci at the remaining points, or absence of point-centred exceptional divisors above them, makes the original rational class integral and preserves its exact endpoint numerical pair.

The companion also gives a local nodal-smoothing flop which creates index two; it does not assert a compact Calabi–Yau counterexample or unbounded indices. Those local Cartier questions remain meaningful for exact-pair transport. They are no longer needed for the source volume bound (4).

The integral extraction theorem is stated once here for use by other actual constructions, including a canonical target carrying a newly descended integral Weil polarization. Each application must prove that its divisor is an integral Weil $\mathbf Q$-Cartier nef-big class on the specified projective canonical target. Rational numerical proportionality alone, without such an integral descended divisor, does not meet the theorem's input.
