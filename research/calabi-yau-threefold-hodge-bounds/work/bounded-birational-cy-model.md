# Bounded smooth models of a birationally bounded Calabi–Yau collection

Research date: 2026-10-16. Status: new scoped theorem, pending independent mathematical review. This supplies bounded polarized representatives after choosing a flop model. It does not assert boundedness of every model in a flop class.

## Result

Let $\mathscr C$ be a birationally bounded collection of smooth projective strict Calabi–Yau threefolds over $\mathbf C$. There are finitely many smooth projective families

\[
p_i:\mathcal Z_i\longrightarrow S_i
\]

over finite-type bases and relatively very ample line bundles $\mathcal A_i$ such that every $X\in\mathscr C$ is connected by a finite sequence of projective flops to a fibre $Z=(\mathcal Z_i)_s$.

The bases may be chosen so that their fibres are themselves strict Calabi–Yau threefolds. The pairs

\[
\bigl(A^3,c_2(Z)\cdot A\bigr),
\qquad A=\mathcal A_i|_Z,
\tag{1}
\]

belong to a finite set. In particular, there is a constant $v$ depending only on a birational bounding family for $\mathscr C$ such that every $X\in\mathscr C$ has a smooth flop model with a very ample Cartier divisor $A$ satisfying

\[
A^3\leq v.
\tag{2}
\]

The assertion uses birational boundedness itself; finiteness of Hodge numbers is not its input.

## Family input

The relevant result is Kollár–Mori, *Classification of three-dimensional flips* (1992), Proposition 12.4.2. Its family statement is printed explicitly as [Lin, *Birational unboundedness of $\mathbf Q$-Fano threefolds*, Theorem 3.1, p. 10](https://arxiv.org/pdf/math/0011242#page=10).

For a flat projective family of terminal $\mathbf Q$-factorial threefolds over a connected normal quasi-projective base, after a finite étale Galois base change the family MMP produces a flat projective family, birational on every fibre, whose fibres remain terminal and $\mathbf Q$-factorial. Its output is relatively minimal or has the Mori-fibre alternative. The original reference is the [1992 Kollár–Mori paper](https://doi.org/10.1090/S0894-0347-1992-1149195-9), not their later book. The fibrewise statement was checked in Lin's displayed theorem; the original publisher PDF was unavailable in this research session.

Keeping $\mathbf Q$-factoriality of the output fibres is useful: spreading a generic minimal model without this additional control would not alone exclude singular fibres with projective small resolutions.

For comparison, [Filipazzi–Hacon–Svaldi, *Boundedness of elliptic Calabi–Yau threefolds*, §6.2, pp. 3629–3630](https://ems.press/content/serial-article-files/51137#page=47) applies the same resolution, stratification, and family-MMP mechanism to a birational bounding family. The present use concerns the underlying threefolds and requires no elliptic fibration.

## Resolution and minimal model

Birational boundedness supplies a finite-type projective family whose fibres cover the required birational classes. Resolve the family over the generic point of each relevant irreducible base component and spread the resolution over a dense open subset. Repeat on the closed complement. Noetherian induction gives finitely many smooth projective threefold families

\[
q_i:\mathcal W_i\longrightarrow T_i
\tag{3}
\]

such that each $X\in\mathscr C$ is birational to some fibre. Replace each base by finitely many smooth connected locally closed strata, and discard strata with no relevant fibre.

On a connected stratum, choose a fibre $W_{t_0}$ birational to a strict Calabi–Yau threefold. Birational invariance and deformation invariance of the plurigenera give

\[
h^0(W_t,mK_{W_t})=1\quad\text{for every }m\geq1,
\qquad \kappa(W_t)=0.
\tag{4}
\]

One applicable primary family formulation is [Hacon–McKernan–Xu, *Boundedness of moduli of varieties of general type*, Theorem 1.2 and Corollary 1.4](https://ems.press/content/serial-article-files/32286#page=2). These two statements allow boundary zero and are not restricted to varieties of general type: a smooth family with one good minimal model has the required extension of pluricanonical sections. Equivalently, one may use deformation invariance of plurigenera directly. Also $h^1(W_t,\mathcal O_{W_t})=h^2(W_t,\mathcal O_{W_t})=0$ by constancy of the Hodge numbers in a smooth projective family.

Apply the family MMP to each family in (3). The Mori-fibre alternative is impossible because the fibres have Kodaira dimension zero. We obtain finitely many flat projective families

\[
\mathcal V_i\longrightarrow T'_i
\tag{5}
\]

with terminal $\mathbf Q$-factorial minimal threefold fibres, each birational to the corresponding fibre of (3). The finite étale covers preserve finite type and cover every original geometric point.

Threefold abundance and (4) imply $K_{V_t}\sim_{\mathbf Q}0$. In fact $K_{V_t}\sim0$ is Cartier. To see this, the nonzero section of the reflexive canonical sheaf gives an effective canonical Weil divisor $D_t$. A positive multiple of $D_t$ is linearly equivalent to zero. An effective principal divisor on a projective integral variety is zero, so $D_t=0$. Rational singularities and birational invariance of structure-sheaf cohomology give $h^1(\mathcal O_{V_t})=h^2(\mathcal O_{V_t})=0$.

## Smoothness of the required representative

Fix $X\in\mathscr C$ and its birational fibre $V_t$ in (5). Both are projective terminal $\mathbf Q$-factorial threefolds with nef canonical divisors. [Kollár, *Flops*, Theorem 4.9, p. 24](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/935429C246CD9BA763F639D42166A39D/S0027763000001240a.pdf/div-class-title-flops-div.pdf#page=10) factors this birational map into finitely many algebraic flops. Theorem 2.4 and Corollary 4.11 of that paper show that these minimal models have the same analytic singularities. Since $X$ is smooth, $V_t$ is smooth.

For a flat proper family, the set of base points with smooth fibre is open: remove the proper image of the relative nonsmooth locus. Restrict each family (5) to this open subset. Every representative required for $\mathscr C$ survives. The resulting families are the $p_i:\mathcal Z_i\to S_i$ in the theorem, and every fibre is strict Calabi–Yau by the preceding paragraph.

## Bounded polarization

Choose a relatively very ample line bundle $\mathcal A_i$ on each projective family. A finite-type base has finitely many connected components, and the Hilbert polynomial is locally constant in a flat projective family. Thus the finite collection of families has only finitely many polynomials

\[
\chi\bigl(Z,A^{\otimes n}\bigr)
=\frac{A^3}{6}n^3+\frac{c_2(Z)\cdot A}{12}n.
\tag{6}
\]

Their coefficients prove (1) and (2). The argument is existential; it does not compute an effective numerical value of $v$ from equations for the original bounding family.

## Scope for iteration

The theorem supplies a bounded polarized **choice** of a smooth minimal model for every birational class in $\mathscr C$. It applies equally to the whole flop closure of $\mathscr C$, because that closure has the same birational classes.

It does not bound the ample degree on an arbitrarily prescribed flop model. When used to iterate an incoming-degeneration theorem, replacing a generic fibre by the chosen bounded model still requires a separate argument producing a compatible degeneration with the appropriate central singularities and birational central component. That replacement is not asserted here.
