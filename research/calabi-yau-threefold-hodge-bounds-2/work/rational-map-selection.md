# Minimal branch degree and actual Cremona descent

Date: 2026-10-28. Batch: continuation after `54d1800`. Status: an attained minimum for a fixed finite extension of a rational field, its exact canonical endpoint, a bounded-cover reduction, and a concrete decreasing Cremona operation. A uniform bound for the minimum is not proved. The deductions below await separate mathematical review.

The [preceding degree reduction](bounded-rational-degree.md) produces a sufficient fixed-adjoint volume condition and shows that arbitrary rational coordinates can make the graph's canonical intersection unbounded, even for a fixed source and rational subfield. Here the selection is made explicit. The new bounded-cover argument shows that eliminating every extracted divisor is stronger than necessary: a uniform weighted branch-degree bound already suffices.

## The attained minimum

Let $X$ be a smooth strict projective Calabi–Yau threefold over $\mathbf C$, put $F=\mathbf C(X)$, and fix a rational subfield $K\subset F$ of degree $[F:K]=e$. A rational coordinate choice $K\simeq\mathbf C(\mathbf P^3)$ gives the finite normalization

$$
q:Y\longrightarrow\mathbf P^3.
$$

For a divisorial valuation $v$ of $K$, let $e_i,f_i$ be the ramification and residue degrees of its extensions to $F$. In characteristic zero define

$$
b(v)=\sum_i(e_i-1)f_i
=e-\sum_i f_i,
\qquad \sum_i e_if_i=e,
\qquad 0\le b(v)\le e-1.
\tag{1}
$$

For each target prime $B$, write $v_B=\operatorname{ord}_B$ and set

$$
\Delta=\sum_B b(v_B)B,
\qquad \beta=\deg\Delta,
\qquad
\beta_{\min}(F/K)=\min_{K\simeq\mathbf C(\mathbf P^3)}\beta.
\tag{2}
$$

The coefficients and degree are nonnegative integers. On a smooth graph $W\xrightarrow{a}X$, $g:W\to\mathbf P^3$, set $M=g^*\mathcal O(1)$. The differential and projection formulas from the preceding note give

$$
M^3=e,
\qquad K_WM^2=\beta-4e.
\tag{3}
$$

Use the source volume form to represent

$$
K_W=\sum_{E\text{ exceptional over }X}a_EE,
\qquad a_E\in\mathbf Z_{>0}.
\tag{4}
$$

Since $M$ is nef, (3) implies $\beta\ge4e$. The set in (2) is nonempty, so the well-ordering of the integers gives an actual minimizing presentation and

$$
\boxed{\beta_{\min}(F/K)\ge4e.}
\tag{5}
$$

This minimum varies the coordinates of the fixed embedded field $K$; it does not replace $K$ by another degree-$e$ subfield of $F$.

There is also an exact equality criterion. The graph factors birationally through $Y$. In (4), $EM^2>0$ precisely when $E$ maps onto a target surface, equivalently when $E$ remains a prime divisor of $Y$. Every term is nonnegative, hence

$$
\boxed{
\beta=4e
\iff Y\text{ extracts no prime divisor over }X
\iff Y\text{ is canonical and }K_Y\sim0.
}
\tag{6}
$$

For the forward implication, the volume form has order zero at every prime of $Y$, so its canonical divisor is the zero Cartier divisor. On the common smooth resolution its divisor is effective, proving canonicality. Conversely, the same form has nonnegative order at every prime of a model birational to smooth $X$. If $K_Y\sim0$, its effective divisor on the projective $Y$ must vanish. The positive orders of exceptional divisorial valuations over smooth $X$ then exclude every extracted prime. Thus $\beta_{\min}=4e$ is exactly the existence of this endpoint among the rational models of the fixed $K$.

## Bounded branch degree is sufficient

**Proposition.** Fix integers $D,B$. Normal connected finite covers of $\mathbf P^3_{\mathbf C}$ of degree at most $D$, with reduced branch divisor of degree at most $B$, occur in finitely many finite-type algebraic families of finite covers.

**Proof.** Parameterize reduced hypersurfaces of degrees at most $B$, including the empty divisor. After finite stratification of their parameter space, resolution in characteristic zero supplies smooth strata $S$ and smooth proper families $V\to S$ with a relative normal-crossings boundary $D_V$, whose complement is

$$
U=V\setminus D_V
\simeq(\mathbf P^3\times S)\setminus\mathcal B.
\tag{7}
$$

One may obtain the stratification by resolving the generic divisor, spreading the resolution over a dense open, and repeating on the lower-dimensional complement. Finite base changes to define the resolution or its components are harmless for boundedness.

For fixed $e\le D$, degree-$e$ finite étale covers of $U_s$ are classified by $S_e$-torsors through the usual permutation representation. [SGA 1, Exposé XIII, Corollary 2.9, pp. 288–289](https://arxiv.org/pdf/math/0206203#page=304) states that, for the complement of a relative normal-crossings divisor in a smooth proper family, the relevant nonabelian $R^1$ sheaf is locally constant constructible and has the required base-change property when the group orders are invertible. Its stalks are finite. The characteristic-zero setting permits the constant group $S_e$; Corollaries 2.6–2.7 give the more general provenance.

Represent $R^1(U/S)_*S_e$ by a finite étale scheme $M_e\to S$. Its tautological class lifts étale-locally to an actual torsor by the definition of the $R^1$ sheaf. Quasi-compactness gives finitely many finite-type étale charts $T_i\to M_e$ carrying such representatives. Associated permutation covers give actual families $U'_i\to U\times_ST_i$. Automorphisms may prevent a universal cover on $M_e$ itself; these local representatives are sufficient.

Take smooth integral components of the charts and normalize $\mathbf P^3\times T_i$ in the corresponding covering algebra. The normalization is finite; see [Stacks, Lemma 29.54.15](https://stacks.math.columbia.edu/tag/03GR). Its generic fibre is normal by localization and geometrically normal because the base field has characteristic zero; the latter implication is [Stacks, Lemma 10.165.1](https://stacks.math.columbia.edu/tag/037Y). Generic flatness and [EGA IV, Theorem 12.2.4(iv), p. 183](https://www.numdam.org/item/PMIHES_1966__28__5_0.pdf#page=182) give dense opens $T_i^\circ$ where the geometric fibres are normal. These fibres are pure of dimension three: the total components dominate $\mathbf P^3\times T_i$, and the smooth base's local parameters cut fibres of dimension at least three, while finiteness over $\mathbf P^3$ bounds the dimension above by three. Consequently each component meets the prescribed open cover. Each normal fibre is therefore the desired normalization in its open covering algebra.

This shrinking retains all classes after a further finite stratification. Let $M_e^\circ$ be the union of the images of the good opens $T_i^\circ$. It contains every generic point of $M_e$. Since $M_e\to S$ is finite, the image of $M_e\setminus M_e^\circ$ is a closed subset of smaller dimension. Outside it every cover class has a good representative; repeat the construction on that closed subset. Noetherian induction terminates. This explicitly avoids assuming that normalization commutes with arbitrary base change.

Finally, [purity of the branch locus](https://stacks.math.columbia.edu/tag/0BMB) makes every normal finite cover of the smooth target étale outside its divisorial branch support. Thus the construction captures every cover in the proposition, with no additional unrecorded branch locus. $\square$

Every nonzero coefficient in (2) is at least one, so

$$
\deg\operatorname{Supp}\Delta\le\beta.
\tag{8}
$$

It follows that a uniform selection

$$
\boxed{
[F:K]\le D,
\qquad \beta_{\min}(F/K)\le B(D)
}
\tag{9}
$$

places the normalizations $Y$ in bounded families and the original $X$ in a birationally bounded class. The inherited smooth Calabi–Yau boundedness transfer then bounds their Hodge numbers, as in the preceding note. The covers need not be Galois, canonical, or $K$-trivial. In particular, (9) permits $\beta_{\min}>4e$ and retains the corresponding extracted divisors inside the bounded family.

## An actual decreasing operation

Choose four noncoplanar points $p_0,\ldots,p_3$ of the current target and use them as coordinate vertices. The standard cubic Cremona involution is

$$
\chi[x_0:x_1:x_2:x_3]
=[x_1x_2x_3:x_0x_2x_3:x_0x_1x_3:x_0x_1x_2].
\tag{10}
$$

Postcomposition preserves the embedded field $K\subset F$ and its degree $e$. Let $v_i$ be the exceptional valuation of the ordinary blowup of $p_i$, and write $m_i=\operatorname{mult}_{p_i}\Delta$. Then the actual weighted branch degree after postcomposition is

$$
\boxed{
\beta'=3\beta-\sum_{i=0}^3m_i+\sum_{i=0}^3b(v_i).
}
\tag{11}
$$

To check the strict-transform term, let $P$ be a homogeneous equation of a branch component of degree $d$. Substitute the four cubic monomials in (10). The minimum exponent of the $i$th variable among the resulting monomials is $d-\max\{a_i:x_0^{a_0}\cdots x_3^{a_3}\text{ occurs in }P\}$, exactly $\operatorname{mult}_{p_i}P$. Removing these four common factors gives degree $3d-\sum_i\operatorname{mult}_{p_i}P$. This also handles a coordinate plane component: its degree becomes zero because it is contracted. Summing with the original branch coefficients gives the first two terms in (11).

Away from the coordinate planes, $\chi$ is an isomorphism, so all remaining possible branch primes are the four new coordinate planes. At their generic points the inverse map has ordinary first-order vanishing of the three local coordinates at $p_i$. Their valuations on the old field are therefore precisely $v_i$, and their branch coefficients are (1). This proves the last term of (11), including ramification created over the four centres.

Consequently the explicitly checkable condition

$$
\boxed{
\sum_{i=0}^3\bigl(\operatorname{mult}_{p_i}\Delta-b(v_i)\bigr)>2\beta
}
\tag{12}
$$

produces a strict decrease without changing the source or rational subfield. The simpler sufficient inequality $\sum_i m_i>2\beta+4(e-1)$ follows from (1). Any iteration of such decreases terminates, since $\beta$ is an integer bounded below by $4e$.

Every global minimizing presentation consequently satisfies

$$
\sum_{i=0}^3\bigl(\operatorname{mult}_{p_i}\Delta-b(v_i)\bigr)\le2\beta
\tag{13}
$$

for every noncoplanar quadruple. Termination of the displayed operation yields only a presentation satisfying (13); it does not establish that this presentation realizes the global minimum.

## Remaining selection

The [Hacon–McKernan Sarkisov theorem, Theorems 1.1 and 1.3](https://arxiv.org/pdf/0905.0946#page=1) factors a birational map between terminal $\mathbf Q$-factorial Mori fibre spaces into links. It does not assert that the branch invariant (2) decreases along those links, nor does it supply centres satisfying (12). No such implication is used here.

For the actual index bound $D=29700$ from [the rational-target construction](rc-canonical-surface.md), the unresolved requirement is (9), for at least one selected rational subfield and presentation per source. Equality with $4e$ would be sufficient but is unnecessary. The formulas above provide a concrete same-field improvement when (12) holds; they do not force that inequality, bound a local minimum, or prove a degree-only birational or Hodge bound.
