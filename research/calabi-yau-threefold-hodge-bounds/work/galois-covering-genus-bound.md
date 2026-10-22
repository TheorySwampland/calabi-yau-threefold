# A genus bound for Galois covering evaluation

Date: 2026-10-22. Status: a new complete deduction from ramification, adjunction and the covering-degree theorem, pending independent review. Bounded geometric genus gives an absolute primitive-volume and Hodge bound for the stated Galois evaluation class, independently of the evaluation degree. The unrestricted rank-one problem remains open.

## Result and precise scope

Let $X$ be a smooth strict projective Calabi–Yau threefold with $\rho(X)=1$, and let $L$ be its primitive ample numerical generator. Put $d=L^3$. Suppose an algebraic covering family of integral curves admits a normalized evaluation diagram

\[
 Y\xrightarrow{p}X,\qquad q:Y\longrightarrow T,
 \qquad\dim T=2,
\tag{1}
\]

such that, after restricting the parameter to a nonempty open:

* $Y,T$ are smooth and integral, and $q$ is smooth and proper with connected curve fibres $F$ of genus $g\geq2$;
* $p$ is dominant and quasi-finite, and $p|_F$ is the normalization of its integral image $C$;
* the finite function-field extension $\mathbf C(Y)/\mathbf C(X)$ is Galois.

Let $e=L\cdot C$. Then

\[
 \boxed{e\leq4(g-1),\qquad d\leq1728(g-1)^3.}
\tag{2}
\]

In particular, for a fixed integer $G\geq2$, all such target threefolds with $g\leq G$ belong to a bounded family and have uniformly bounded Hodge sums. No bound on $\deg p$, no rationality of $T$, and no assumption that an evaluation degree is one are imposed.

It suffices initially to assume quasi-finiteness in a neighbourhood of the complete general fibre of $q$: properness of $q$ then allows restriction of $T$ so that $p$ is quasi-finite everywhere in (1). Removing points from individual fibres is not allowed in this reduction.

For arbitrary $X$, the genus-one case with an étale finite normalization is excluded from (2). If $X$ is simply connected, that étale case is impossible, as proved below. Thus on the simply connected rank-one class, bounded genus alone suffices under the other hypotheses in (1).

## Passing to the finite normalization

Let $Z$ be the normalization of $X$ in $\mathbf C(Y)$. It is finite over $X$ because the extension is finite and $X$ is a complex projective variety. The evaluation factors as

\[
 Y\xhookrightarrow{j}Z\xrightarrow{f}X,
\tag{3}
\]

with $j$ an open immersion. This is the normal, quasi-finite form of [Zariski's Main Theorem, Stacks Lemma 76.34.2](https://stacks.math.columbia.edu/tag/05W7). The good complete fibres are contained in this open subset of the finite normalization.

Therefore the ramification calculation near $F$ contains no exceptional divisor of a birational map to $Z$. Such divisors would be a genuine additional term if quasi-finiteness along the complete fibre were dropped. They are not silently discarded here.

The variety $Z$ need not be smooth everywhere. It is smooth along $Y$, and all intersections below are computed on the smooth $Y$ containing the complete $F$.

## Exact branch identity

Let $B_1,\ldots,B_s$ be the prime divisorial branch components of the finite Galois map $f$. All primes above a fixed $B_i$ have the same ramification index $n_i\geq2$. This follows from transitivity of the Galois action on the extensions of the generic divisorial valuation; see [Stacks, Lemmas 15.114.1–2](https://stacks.math.columbia.edu/tag/09E3).

Write $R_i$ for the reduced inverse image of $B_i$, restricted to $Y$. On $Y$,

\[
 p^*B_i=n_iR_i,
 \qquad
 R=\sum_{i=1}^s(n_i-1)R_i,
 \qquad
 K_Y=p^*K_X+R.
\tag{4}
\]

The coefficient $n_i-1$ is the characteristic-zero Jacobian coefficient: at the generic point of a ramification component, a transverse local parameter downstairs pulls back to a unit times the $n_i$th power of a uniformizer upstairs, whose differential has order $n_i-1$.

Each $B_i$ is Cartier because $X$ is smooth. Picard number one and numerical primitivity give

\[
 B_i\equiv a_iL,\qquad a_i\in\mathbf Z_{\geq1}.
\]

A general $F$ is contained in none of the finitely many ramification divisors. Set $r_i=R_i\cdot F$. Since $R_i$ is integral Cartier on the smooth $Y$, this is an integer. Projection formula and (4) give

\[
 \boxed{a_i e=n_i r_i.}
\tag{5}
\]

Thus every $r_i$ is positive: $a_ie>0$. In particular, a branch divisor cannot be missed by the general member in the Galois case.

The normal bundle of $F$ in $Y$ is trivial because $F$ is a smooth fibre of $q$. Adjunction and $K_X\sim0$ therefore give

\[
 \boxed{2g-2=R\cdot F=\sum_{i=1}^s(n_i-1)r_i.}
\tag{6}
\]

If there were no divisorial branch, (6) would give $g=1$. Hence the assumption $g\geq2$ ensures $s\geq1$.

Combining (5) and (6), and using $n_i\leq2(n_i-1)$, yields

\[
 \boxed{
 e\sum_{i=1}^s a_i
 =\sum_{i=1}^s n_i r_i
 \leq4g-4.}
\tag{7}
\]

Since $\sum a_i\geq1$, this proves the covering-degree bound in (2). The same identities also give

\[
 \boxed{s\leq2g-2,\qquad n_i\leq2g-1,
 \qquad \sum_i a_i\leq4g-4.}
\tag{8}
\]

Indeed, every summand in (6) is a positive integer, and $r_i\geq1$. These estimates control branch components, their Cartier numerical degrees, and their inertia orders. They do not assert a bound on the whole Galois group.

## Primitive volume and Hodge consequence

The genus-independent covering theorem in [curve-center-multiplicity.md](curve-center-multiplicity.md) gives

\[
 d\leq27e^3.
\]

Together with (7), this proves $d\leq1728(g-1)^3$. The argument uses the degree of an image curve, with no extra factor of $\deg p$: by hypothesis the selected fibre maps to its image as its normalization.

The [integral-polarization argument](integral-small-transition.md) records that bounded ample cube on the target class gives a bounded family, using the uniform very-ampleness of $8L$. For an explicit coarse Hodge estimate, the elementary inequality in [polarized-bound.md](polarized-bound.md) gives

\[
 h^{1,1}(X)+h^{2,1}(X)
 \leq38(8L)^3
 \leq33\,619\,968\,(G-1)^3
 \qquad(g\leq G).
\tag{9}
\]

The role of this constant is only to make the uniform quantifier explicit. No optimality is claimed.

## The étale exception and simple connectedness

If the finite normalization $f:Z\to X$ has no divisorial branch, it is étale by [purity of the branch locus, Stacks Lemma 58.21.4](https://stacks.math.columbia.edu/tag/0BMB), since $Z$ is normal and $X$ is smooth. Then (6) gives $g=1$, and there is no nonzero branch class to use in (7). For a general, not necessarily simply connected $X$, the volume estimate is not asserted in this case.

Suppose now that $X$ is simply connected. The connected finite étale map $f$ must be an isomorphism. Equation (3) then identifies $Y$ with an open subset of $X$. The map $q$ defines a dominant rational map from $X$ to a projective compactification of the positive-dimensional surface $T$. Its general fibre $F$ is complete and lies in the domain of this map. The closure in $X$ of the pullback of a general ample divisor on that compactification is a nonzero effective Cartier divisor $D$ with $D\cdot F=0$. This contradicts $\rho(X)=1$, because every nonzero effective divisor is numerically a positive multiple of $L$.

Thus the étale alternative cannot occur for simply connected $X$. In particular, a simply connected rank-one target cannot have a Galois normalized elliptic evaluation that is quasi-finite along its complete general fibre. The known multiple-member elliptic covering phenomenon is not excluded; its evaluation need not be Galois.

## A branch condition weaker than Galois

The degree bound needs only one sufficiently ramified branch divisor. In the same quasi-finite setting, allow the finite normalization $f$ to be non-Galois and let $B\equiv aL$ be a prime branch divisor. Write on $Y$

\[
 p^*B=\sum_j n_jD_j,
 \qquad
 R_B=\sum_j(n_j-1)D_j.
\]

If every prime above $B$ has index at least two, then $p^*B\leq2R_B\leq2R$. Intersecting with $F$ gives

\[
 ae\leq4g-4,
\]

so (2) and the Hodge consequence remain valid. It is enough that the components with index one have zero intersection with the general fibre.

For a quantitative account of the failure, put

\[
 U_B=\sum_{n_j=1}D_j.
\]

The exact coefficient comparison gives

\[
 p^*B-U_B\leq2R_B\leq2R,
 \qquad
 \boxed{ae\leq U_B\cdot F+4g-4.}
\tag{10}
\]

The unramified components above a branch divisor supply the uncontrolled intersection term. Their contribution is zero in the Galois case, but it is not controlled by the genus in a general finite cover.

Consequently, if a quasi-finite genus-$g\leq G$ evaluation has

\[
 d>1728(G-1)^3,
\]

then every divisorial branch component must have an unramified component meeting $F$, and (10) forces

\[
 U_B\cdot F\geq ae-4g+4>0.
\tag{11}
\]

This is a condition on the actual sheets encountered by the covering member, not merely on the abstract existence of an unramified sheet somewhere in the cover.

## Why a Galois closure is not a reduction

Passing to the Galois closure changes the normalization fibres. For a connected lifted component $F'\to F$ of degree $\nu$, Riemann–Hurwitz reads

\[
 2g(F')-2=\nu(2g(F)-2)+\deg R_{F'/F}.
\tag{12}
\]

The ramification in (12) includes branching introduced above the formerly unramified sheets in (10). Neither $\nu$ nor this new ramification is bounded by the original genus in the present argument. Resolving the Galois closure can also introduce exceptional loci meeting the lifted complete fibres. Thus neither the bounded-genus hypothesis nor quasi-finiteness along those fibres can be carried across without additional work.

The theorem applies to an actual Galois evaluation in the stated geometric form. It does not promote an arbitrary covering family to that form.

For simply connected $X$, [the branch-monodromy extension](branch-monodromy-genus-bound.md) obtains the same genus-to-volume bound from any nontrivial Galois intermediate extension, and hence from nilpotent monodromy. It also shows that a reduced branch divisor which is simple normal crossing outside finitely many points makes the original evaluation abelian Galois. These criteria retain quasi-finiteness along the complete general fibre; they leave nonregular primitive monodromy and curves of non-simple-normal-crossing branch points as possible obstructions, so they do not settle the unrestricted problem.

[The discrepancy extension](ramification-discrepancy-genus-bound.md) proves that quasi-finiteness along the complete general fibre is automatic in genus one. Without quasi-finiteness, a canonical half-branch pair $(X,\tfrac12B)$ preserves the branch inequality, while a canonical nontrivial Galois intermediate normalization gives the genus-to-volume bound directly.

[The iterated-blowup extension](iterated-blowup-covering-genus-bound.md) proves $d\leq(g-1)^3$ for arbitrary ordinary point blowups, including infinitely near centres. It also bounds disjoint smooth curve centres followed by points over $\mathbf P^2$, or over a normal base with a retained horizontal point exceptional divisor; one smooth curve centre followed by points is bounded over any normal projective base. These statements require a global $q$ on the entire projective blowup. Multiple curve centres without such a horizontal point over an arbitrary normal base, general later curve centres, and extension from an open family remain unresolved.

## Relation to the remaining jet route

For a fixed integer $G\geq2$, the accepted moving-kernel calculation can produce curves of genus at most $G$ from an actual section with normalized multiplicity exceeding $(1+6/G^{1/3})d^{1/3}$, when $d\geq G$; see [the genus-$G$ deduction](accepted-semiampleness-polarization-gap.md). If $d>1728(G-1)^3$, no such produced family can simultaneously have a Galois evaluation and quasi-finiteness along the complete general fibre.

For non-Galois quasi-finite evaluation of genus at least two, every branch component must instead exhibit the positive unramified-sheet term (11). If evaluation is not quasi-finite along the complete general fibre, horizontal exceptional contributions remain a distinct possibility. These alternatives are not eliminated by the present theorem.

The result supplies a general mechanism turning a genus bound into an absolute volume bound, rather than another scalar multiplicity estimate. What is missing globally is a theorem providing such a bounded-genus family with sufficient ramification, or controlling the unramified-sheet and exceptional contributions for arbitrary evaluations.
