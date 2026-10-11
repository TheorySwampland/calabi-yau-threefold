# Construction route

Recorded on 2026-10-12. Scope: smooth connected projective complex threefolds with trivial canonical bundle and vanishing \(H^1(\mathcal O)\) and \(H^2(\mathcal O)\). This note rules out several proposed ways of making construction parameters unbounded; it does not prove the unrestricted Hodge bound. The deductions below are exploratory and have not received independent review.

## Fiber product obstruction

Let \(p_i:S_i\to C\) be relatively minimal elliptic surfaces with section, and assume the fiber product \(W=S_1\times_C S_2\) is normal and has a smooth projective crepant resolution \(X\to W\). A section excludes multiple fibers. Put \(L_i=(R^1p_{i*}\mathcal O_{S_i})^\vee\); the elliptic canonical bundle formula and fiber-product duality give

\[
\omega_{S_i}=p_i^*(\omega_C\otimes L_i),\qquad
\deg L_i=\chi(\mathcal O_{S_i}),\qquad
\omega_W=f^*(\omega_C\otimes L_1\otimes L_2).
\]

Assume \(X\) belongs to the class in the question. The morphism \(X\to C\) has connected fibers, so the Leray edge map injects \(H^1(C,\mathcal O_C)\) into \(H^1(X,\mathcal O_X)=0\). Thus \(C=\mathbb P^1\). The same argument for \(X\to S_i\) gives \(q(S_i)=0\). Consequently

\[
\chi(\mathcal O_{S_i})=1-q(S_i)+p_g(S_i)=1+p_g(S_i)\geq 1.
\]

The product of the two sections gives a section \(s:C\to W\). Crepancy and \(K_X\sim0\) imply \(K_W\sim0\): push forward the trivialization using normality and the fact that the resolution is an isomorphism in codimension one. Restricting \(\omega_W\) to \(s(C)\) now gives

\[
\chi(\mathcal O_{S_1})+\chi(\mathcal O_{S_2})=2.
\]

Both Euler characteristics must equal one. In particular, the usual relatively minimal elliptic surfaces here are rational elliptic surfaces. There is no room to replace one of the rational surfaces by an elliptic surface of arbitrarily large holomorphic Euler characteristic. A \(K3\times E\) product corresponds to the excluded pair \(2+0\); its irregularity is positive.

The rational-surface restriction and the nodal semistable construction originate in [Schoen, *On fiber products of rational elliptic surfaces with section*](https://doi.org/10.1007/BF01215188), §2. A recent treatment spells out the canonical-bundle and projectivity requirements in [Đonlagić, §2](https://arxiv.org/html/2504.09383). Projectivity of a small resolution is an additional condition, not a consequence of the local existence of small resolutions.

### Base change

Start with two semistable rational elliptic surfaces over \(\mathbb P^1\), and pull both back by a degree-\(d\) map \(C'\to\mathbb P^1\). After the minimal resolutions, semistability ensures \(L'_i=g^*L_i\), so \(\deg L'_i=d\). Hence the canonical bundle of the new fiber product is pulled back from a line bundle of degree

\[
2g(C')-2+2d.
\]

For a positive integer \(d\), this degree vanishes only when \(g(C')=0\) and \(d=1\). In particular, simultaneous degree-\(d>1\) base change cannot produce a crepant Calabi–Yau resolution. The formula assumes semistable surfaces: additive fibers can require minimal-model corrections, so the bare equality \(\chi'=d\chi\) must not be applied to arbitrary additive base change without checking those corrections.

### Number of singularities

For a rational semistable elliptic surface, write its singular fibers as \(I_{n_t}\). Since \(e(S)=12\),

\[
\sum_t n_t=12.
\]

A common pair \(I_{n_t}\times I_{m_t}\) contributes \(n_tm_t\) ordinary double points to the fiber product. Thus the total node number satisfies

\[
N=\sum_{t\text{ common}}n_tm_t\leq
\Bigl(\sum_tn_t\Bigr)\Bigl(\sum_tm_t\Bigr)=144.
\]

The available singularity budget is already bounded before selecting a projective crepant resolution.

For the standard projective small-resolution class with reduced fibers covered by Proposition 1.2 of [Kapustka–Kapustka, *Fiber products of elliptic surfaces with section and associated Kummer fibrations*](https://arxiv.org/html/0802.3760), the semistable Hodge formulas simplify to

\[
\begin{aligned}
h^{1,1}(X)&=19+\delta+\sum_{t\text{ common}}(n_t-1)(m_t-1),\\
h^{2,1}(X)&=19+\delta-\sum_{t\text{ common}}(n_t+m_t-1),
\end{aligned}
\]

where \(\delta=1\) when the generic elliptic curves are isogenous and \(0\) otherwise. That proposition supplies sufficient conditions for projectivity; these formulas are not being used here to claim all local small resolutions are projective.

The fiber, zero section, and nonidentity components give linearly independent divisor classes. Since \(\rho(S_i)=10\),

\[
\sum_t(n_t-1)\leq8,\qquad\sum_t(m_t-1)\leq8.
\]

Our elementary estimate from these formulas is therefore

\[
h^{1,1}(X)\leq84,\qquad h^{2,1}(X)\leq20,
\qquad h^{1,1}(X)+h^{2,1}(X)\leq104.
\]

This is only a convenient nonoptimal bound in the stated semistable construction class. It is not a proposed universal CY₃ bound.

## Cyclic cover obstruction

For a standard degree-\(m\) cyclic cover \(\pi:X\to Y\) associated with a line bundle \(L\) and a smooth reduced divisor \(B\in|mL|\),

\[
K_X=\pi^*(K_Y+(m-1)L),\qquad
\pi_*\mathcal O_X=\bigoplus_{j=0}^{m-1}L^{-j}.
\]

These are the cover formulas in [Cynk, *Cyclic coverings of Fano threefolds*, Proposition 2.1](https://www.impan.pl/shop/en/publication/transaction/download/product/85223). Its Theorem 1 also gives \(h^{1,1}(X)=h^{1,1}(Y)\) for the smooth Fano cover under consideration.

Take \(Y=\mathbb P^3\) and \(L=\mathcal O(\ell)\), with \(\ell>0\). Intersecting the canonical formula with the pullback of a line shows that \(K_X\sim0\) forces

\[
(m-1)\ell=4.
\]

Thus the only possibilities are

| Cover degree \(m\) | \(\ell\) | Branch degree \(b=m\ell\) | \(h^{1,1}\) | \(h^{2,1}\) |
| --- | --- | --- | --- | --- |
| 2 | 4 | 8 | 1 | 149 |
| 3 | 2 | 6 | 1 | 103 |
| 5 | 1 | 5 | 1 | 101 |

For completeness, the numerical calculation is \(e(B)=b(b^2-4b+6)\), from the tangent-normal sequence of a degree-\(b\) surface in \(\mathbb P^3\), and

\[
e(X)=m\,e(\mathbb P^3)-(m-1)e(B)
=4m-(m-1)b(b^2-4b+6).
\]

Together with \(e(X)=2(h^{1,1}-h^{2,1})\), this produces the table. The structure-sheaf vanishings follow immediately from the direct image decomposition and the vanishing of intermediate line-bundle cohomology on \(\mathbb P^3\).

The calculation excludes unbounded cover degree or branch degree in this construction. A singular branch can add resolution classes, so the smooth table alone is not a bound for every singular cyclic cover. The important obstruction is that the branch still has fixed degree; one cannot independently dial up both its degree and the Calabi–Yau condition.

### Blowup discrepancy

There is an explicit restriction on attempts to add arbitrary blowups to a double-cover construction. Let \(\sigma:\widetilde Y\to Y\) blow up a smooth center of codimension \(r\), and suppose the branch has multiplicity \(\mu\) along the center. Normalizing the pulled-back double cover replaces its covering line bundle by

\[
\widetilde L=\sigma^*L-\lfloor\mu/2\rfloor E.
\]

Consequently,

\[
K_{\widetilde Y}+\widetilde L
=\sigma^*(K_Y+L)
+\bigl(r-1-\lfloor\mu/2\rfloor\bigr)E.
\]

The cover remains crepant by this procedure only if \(\lfloor\mu/2\rfloor=r-1\). Thus a curve center must have multiplicity two or three, and a point center multiplicity four or five. In particular, blowing up a freely chosen smooth branch curve, whose generic multiplicity is one, does not preserve the Calabi–Yau condition. This discrepancy computation agrees with Cynk's Definition 5.1 and Lemma 5.2. It does not exclude other local small resolutions or a different birational construction; that distinction is explicitly necessary in Cynk's Remark 5.5.

The separately derived [scroll obstruction](scroll-obstruction.md) treats an ambient space with unbounded twisting and shows where the branch itself becomes nonreduced.

## Product quotient obstruction

Here is a direct lemma that also permits nonfaithful actions on individual factors.

**Lemma.** Let \(G\subset\operatorname{Aut}(C_1)\times\operatorname{Aut}(C_2)\times\operatorname{Aut}(C_3)\) be finite, acting componentwise on a product of smooth projective curves. If its quotient \(Y\) has a smooth projective crepant resolution with numerically trivial canonical bundle, then \(Y\) is also a finite quotient of a product of three elliptic curves.

**Proof.** Let \(N_i\subset G\) be the subgroup acting trivially on both factors other than \(C_i\). These subgroups are normal, commute, and have trivial pairwise intersections. Their product \(N=N_1N_2N_3\) is therefore normal, and

\[
(C_1\times C_2\times C_3)/N=D_1\times D_2\times D_3,
\qquad D_i=C_i/N_i.
\]

The residual action \(H=G/N\) has no nontrivial element acting on just one \(D_i\). Indeed, if a lift acts trivially on two quotient curves, its two factor actions belong to the corresponding deck groups \(N_j\); multiplying by elements of those groups leaves an element in \(N_i\), which is trivial in \(H\).

A nonidentity automorphism of a smooth projective curve fixes at most finitely many points. Hence every nontrivial residual element has fixed locus of codimension at least two. The quotient map \(p:D_1\times D_2\times D_3\to Y\) has no divisorial ramification, so

\[
K_{D_1\times D_2\times D_3}=p^*K_Y.
\]

Crepancy and numerical triviality on the resolution imply \(K_Y\equiv0\). Restrict the displayed equality numerically to a coordinate curve \(D_i\times\{d_j\}\times\{d_k\}\). It gives \(2g(D_i)-2=0\). Thus each \(D_i\) is elliptic. ∎

The lemma shows why arbitrarily large genera in the initial curve factors do not produce an unbounded parameter for a **crepant** quotient construction: the factorwise branching removes them before the quasi-étale quotient stage. The eventual resolution has a morphism to a quotient of any one elliptic factor, so it also lies in the fibered class.

The crepant hypothesis must not be dropped. [Favale–Gleissner–Pignatelli, §2](https://arxiv.org/html/1810.01122) explain that quotients of products of curves of genus at least two can have resolutions birational to Calabi–Yau minimal models only through noncanonical singularities and further birational modification. Their definition allows terminal singularities in the final minimal model. Neither an intermediate Hodge diamond nor constant plurigenera alone proves that the final model is smooth. Consequently this literature supplies a warning about an omitted hypothesis, not a counterexample to the strict smooth problem.

### A noncrepant test family

The previous caveat suggests checking the necessary holomorphic-form conditions before undertaking a difficult resolution and minimal-model program. There is an elementary calculation for the most direct infinite-genus extension of a small example.

Let \(C_g\) be the smooth projective model of \(y^2=x^{2g+2}-1\), \(g\geq2\), and let \(\alpha(x,y)=(\zeta x,y)\), where \(\zeta\) has order \(n=2g+2\). The holomorphic differentials \(x^{j-1}dx/y\), \(1\leq j\leq g\), have characters \(\zeta^j\). Form \(Y_g=C_g^3/\langle(\alpha,\alpha,\alpha)\rangle\), and let \(\widehat Y_g\) be any smooth projective resolution.

Finite quotients have rational singularities, so the structure-sheaf cohomology of \(\widehat Y_g\) is the invariant cohomology of \(C_g^3\). No weight \(j\), or pair sum \(j+k\), is divisible by \(n\), giving \(q_1=q_2=0\). A triple sum is divisible by \(n\) exactly when

\[
i+j+k=2g+2,\qquad1\leq i,j,k\leq g.
\]

Set \(u=g-i\), \(v=g-j\), \(w=g-k\). The condition is \(u+v+w=g-2\), and the upper bounds \(u,v,w\leq g-1\) are automatic. Thus

\[
p_g(\widehat Y_g)=\binom{g}{2}.
\]

Only \(g=2\) has \(p_g=1\); every \(g>2\) is excluded from being birational to a strict CY₃ before its singularities are resolved explicitly. Since \(p_g\) is a smooth birational invariant, later contractions cannot repair this failure. This eliminates the simplest increasing-genus diagonal family. It does not exclude different character twists, noncyclic groups, or three different curves.

## Remaining mechanism

The constructions above do not touch a general nonfibered CY₃. A still conceivable counterexample would require a genuinely new source of unbounded topology, for example crepant resolutions with unbounded exceptional complexity in a class of canonical CY models not already controlled by a bounded ambient construction or by the fibered boundedness theorem. No such family has been produced here.

Conversely, none of the bounded degree calculations establishes a bounded-degree projective model for every CY₃. Making that leap would assume precisely the missing global input. The useful outcome of this route is elimination of concrete parameter-growth proposals and identification of their exact failure: nontrivial canonical bundle after base change, impossible cyclic-cover degree, positive blowup discrepancy, or noncrepant quotient singularities.
