# Geometric reduction of the Hodge bound

Date: 2026-10-12.

Status: rigorous deductions from the cited literature; no proof or counterexample to the unrestricted proposition is obtained here. The term “target threefold” below means exactly the smooth connected complex projective threefold in the input, with trivial canonical bundle and vanishing $H^1(\mathcal O_X),H^2(\mathcal O_X)$; it does not impose simple connectedness.

Update, 2026-10-22: [the newly accepted numerical-semiampleness input](accepted-semiampleness-branch-closure.md) makes every rational nef divisor in the target q=0 Calabi–Yau setting semiample. Nonsemiample residual cases discussed here are now excluded under that input; the earlier derivations are retained as historical conditional results. Cover, Hodge-transfer and other deductions that do not assume nonabundance remain in force.

## Result

Write $s(X)=h^{1,1}(X)+h^{2,1}(X)$. The target proposition is equivalent to a uniform bound for **simply connected** target threefolds. More precisely:

* Every target threefold with infinite fundamental group satisfies $s(X)\leq22$.
* If $s(Y)\leq B_{\mathrm{sc}}$ for every simply connected target threefold $Y$, then $s(X)\leq\max\{22,B_{\mathrm{sc}}\}$ for every target threefold $X$.
* The known boundedness theorem for fibered threefolds removes every smooth deformation and smooth Calabi–Yau birational equivalent of a fibered target threefold as a possible source of unbounded Hodge numbers.
* This removal leaves a nonempty class. In particular, the entire class with Picard rank one is outside that deformation/birational collection. A smooth quintic threefold is an example.
* A further bounded subclass consists of simply connected target threefolds of bounded Picard rank admitting a rational nef divisor of numerical dimension two: by the derived result in [exceptional-surface.md](exceptional-surface.md), either the divisor is semiample or $2\leq h^{2,1}\leq\rho$. At Picard rank two, the only possible nonsemiample Hodge pair is $(2,2)$.

Thus finite covering degree and infinite fundamental group are not essential obstacles to this particular Hodge-number question. The remaining difficulty already occurs among simply connected threefolds with no fibered model reachable by smooth deformation and smooth Calabi–Yau birational equivalence.

## Cover argument

### Hodge injection

Let $p:Y\to X$ be finite étale of degree $d$ between smooth projective varieties. The cohomological transfer satisfies

$$
p_*p^*=d\,\mathrm{id}_{H^k(X,\mathbb Q)}.
$$

Hence $p^*$ is injective over $\mathbb Q$ and $\mathbb C$. It preserves Hodge type, so

$$
h^{p,q}(X)\leq h^{p,q}(Y).
$$

One can also see the injection algebraically: the trace splits $\mathcal O_X\hookrightarrow p_*\mathcal O_Y$ after division by $d$, and the étale identity $\Omega_Y^p\simeq p^*\Omega_X^p$ and projection formula give a split injection on sheaf cohomology. This proof needs neither a Galois assumption nor a uniform bound on $d$.

### Finite fundamental group

If $\pi_1(X)$ is finite, the universal cover $p:Y\to X$ is a finite étale morphism of smooth projective varieties. It has trivial canonical bundle because $K_Y=p^*K_X$. Simple connectedness gives $H^1(Y,\mathbb C)=0$ and therefore $H^1(Y,\mathcal O_Y)=0$. Serre duality and $K_Y\simeq\mathcal O_Y$ give

$$
H^2(Y,\mathcal O_Y)\simeq H^1(Y,K_Y)^*=0.
$$

Consequently $Y$ is itself a simply connected target threefold, and $s(X)\leq s(Y)$. There is no need to classify its deck transformation group.

The same Serre-duality observation shows that, in dimension three with trivial canonical bundle, the two structure-sheaf vanishings in the input are equivalent. This is why the convention in Hashimoto–Kanazawa, which explicitly imposes only $H^1(\mathcal O_X)=0$, matches the input exactly.

### Infinite fundamental group

The Beauville–Bogomolov decomposition implies that a target threefold with infinite fundamental group has a finite étale cover of one of the following forms:

| Cover $Y$ | $h^{1,1}(Y)$ | $h^{2,1}(Y)$ | Immediate bound on $s(X)$ |
| --- | ---: | ---: | ---: |
| Abelian threefold $A$ | $9$ | $9$ | $18$ |
| $S\times E$, with $S$ a K3 surface and $E$ an elliptic curve | $21$ | $21$ | $42$ |

For the cover statement in the exact projective class, see [Hashimoto–Kanazawa, introduction](https://arxiv.org/html/1409.7601v3). The first Hodge calculation uses $h^{p,q}(A)=\binom3p\binom3q$. The second follows from Künneth:

$$
h^{1,1}(S\times E)=20+1,
\qquad
h^{2,1}(S\times E)=20\cdot1+1\cdot1.
$$

Thus $42$ is an elementary bound requiring the decomposition theorem but no classification of the quotient action.

The classification sharpens it. Type K means an étale quotient of $S\times E$; type A means an étale quotient of an abelian threefold. [Hashimoto–Kanazawa, Theorem 3.4 and Theorem 6.1](https://arxiv.org/html/1409.7601v3) give respectively $\rho(X)\leq11$ and $\rho(X)\leq3$. Their Theorem 1.1 establishes eight deformation classes of type K. We use only the Picard-rank inequalities, not any moduli count.

Here is the deduction of the sharper Hodge bound. Since $H^{2,0}(X)=H^{0,2}(X)=0$, the Lefschetz $(1,1)$ theorem gives $\rho(X)=b_2(X)=h^{1,1}(X)$. Both types of cover have Euler characteristic zero. Multiplicativity under a finite étale cover and the target Hodge diamond give

$$
0=e(X)=2\bigl(h^{1,1}(X)-h^{2,1}(X)\bigr).
$$

Therefore type K has $s(X)\leq22$, and type A has $s(X)\leq6$. This proves the asserted uniform bound $22$ for the infinite-fundamental-group class. The Enriques Calabi–Yau threefold, of type K with $\rho=11$, attains $22$ in this subclass.

### Augmented irregularity

Define $\widetilde q(X)$ as the largest $h^1(Y,\mathcal O_Y)$ over connected finite étale covers $Y\to X$. The preceding decomposition separates the possibilities as

$$
\widetilde q(X)=
\begin{cases}
0,&\pi_1(X)\text{ finite},\\
1,&X\text{ of type K},\\
3,&X\text{ of type A}.
\end{cases}
$$

For type K, every connected finite étale cover of $S\times E$ is $S\times E'$ for an isogeny $E'\to E$, since $S$ is simply connected. A common finite étale cover then shows that no cover of $X$ has irregularity greater than one. The type A upper bound is the dimension; the finite-group case follows from the vanishing of the first rational Betti number of every finite cover. Thus $\widetilde q=2$ cannot occur here.

## Fibration reduction

[Engel–Filipazzi–Greer–Mauri–Svaldi, Corollary 1.2, proved as Corollary 8.3](https://arxiv.org/html/2507.00973v1#S8) states boundedness of Calabi–Yau threefolds admitting a fibration. Definition 2.1 includes the input class. Their fibration is a proper morphism of normal projective varieties with connected fibers and base dimension strictly between zero and the source dimension. The result includes genus-one, K3-surface, and abelian-surface fibrations; neither a section nor a polarization is an assumption. We use this theorem as a literature input, not as a result reproved in this exploration.

A bounded algebraic family has bounded Betti numbers on its smooth fibers: stratify its finite-type parameter space and apply topological local triviality on a finite stratification. For target threefolds,

$$
h^{1,1}=b_2,
\qquad
h^{2,1}=\frac{b_3-2}{2}.
$$

It follows that there is a single constant $B_{\mathrm{fib}}$ for all fibered target threefolds. The theorem need not supply an effective value.

[Batyrev's theorem](https://arxiv.org/abs/alg-geom/9710020) says that birational smooth projective varieties with trivial canonical bundle have the same Betti numbers. In dimension three, the displayed formulas imply equality of the two Hodge numbers relevant here. In a connected smooth proper family of target threefolds, the Betti numbers are also constant.

Let $\mathcal F^*$ denote the class obtained from fibered target threefolds by any finite sequence of the following operations:

* Passing to a fiber of a connected smooth proper family of target threefolds containing the given variety.
* Replacing the variety by a birational smooth projective target threefold.

Then $s(X)\leq B_{\mathrm{fib}}$ throughout $\mathcal F^*$. The number of operations is irrelevant because each preserves $s$ exactly.

Suppose now that the target proposition fails. Choose $X_n$ with $s(X_n)\to\infty$. Discard a finite initial part so that $s(X_n)>\max\{22,B_{\mathrm{fib}}\}$. Each $X_n$ has finite fundamental group and its universal finite étale cover $Y_n$ satisfies

$$
s(Y_n)\geq s(X_n)\longrightarrow\infty.
$$

No $Y_n$ belongs to $\mathcal F^*$. This gives a precise necessary form of a counterexample sequence: simply connected target threefolds outside $\mathcal F^*$, with unbounded Hodge sum. Conversely, a uniform bound on this remaining simply connected class, together with $B_{\mathrm{fib}}$ and $22$, proves the original proposition.

This argument does not replace a morphism fibration by an arbitrary rational map. Every projective variety has many rational maps to lower-dimensional projective spaces; that observation does not put it in the theorem's fibered class. The intermediate birational models above must remain smooth projective varieties with trivial canonical bundle.

## Nonempty remaining class

A fibration $f:X\to Z$, with $0<\dim Z<3$, produces a nef nonzero divisor $D=f^*A$ for an ample divisor $A$ on $Z$, with

$$
D^3=0.
$$

Indeed, $D$ has positive intersection with a curve dominating a curve in $Z$, and its cube vanishes by the dimension of the base. If $\rho(X)=1$, every nonzero nef numerical divisor class is a positive multiple of an ample class, and hence has positive cube. Such an $X$ therefore has no fibration.

Every variety reached from it by the two operations defining $\mathcal F^*$ still has $b_2=\rho=1$, by the Hodge vanishings and the invariance just proved. Thus no Picard-rank-one target threefold lies in $\mathcal F^*$.

For example, a smooth quintic hypersurface in $\mathbb P^4$ is simply connected and has Picard rank one by the Lefschetz hyperplane theorem. Adjunction gives trivial canonical bundle, and the hypersurface exact sequence gives the required structure-sheaf vanishings. This supplies a concrete target threefold in the remaining class. The example is not evidence for unboundedness: all smooth quintics form one deformation family. Its role is to rule out the attempted claim that every target threefold can be made fibered by the operations used above.

## Nef divisor obstruction

On a simply connected target threefold, the existence of a **semiample** Cartier divisor $D$ with $0<\nu(D)<3$ produces a fibration by taking the Stein factorization of the morphism defined by a sufficiently divisible multiple. Conversely, the pullback of an ample divisor under a fibration is such a divisor. Thus the issue is partly the existence of a nonbig rational nef class, and partly its semiampleness; these are separate problems.

[Lazić–Oguiso–Peternell, Proposition 2.2](https://arxiv.org/html/1601.01273) implies that a nef Cartier divisor $D$ which is not semiample satisfies

$$
\kappa(X,D)=-\infty,
\qquad
D^3=0,
\qquad
c_2(X)\cdot D=0.
$$

Consequently, if a simply connected target threefold admits no fibration, every numerically nonzero nef Cartier divisor with $D^3=0$ must satisfy these two additional obstructions: $c_2\cdot D=0$ and $\kappa(D)=-\infty$. In particular, any nef Cartier divisor with $D^3=0$ and $c_2\cdot D>0$ puts the threefold inside the bounded fibered class.

This is only a restriction on an existing rational nef divisor. A real boundary ray need not be rational; a rational boundary divisor may be big and yield a birational contraction; and Picard rank one admits no nonzero nef class of cube zero at all. Hence this criterion cannot currently remove the remaining class.

Likewise, solving the cubic intersection equation $D^3=0$ over $\mathbb Q$ in a high-dimensional divisor lattice does not place its solution in the nef cone. A numerical isotropy theorem needs a separate argument producing nefness on a permitted minimal model, followed by nonvanishing or semiampleness. Results guaranteeing rational curves also do not supply these steps: a rational curve can belong to a birational contraction instead of a fibration.

### Numerical dimension two

[Lazić–Oguiso–Peternell, Theorem 1.3](https://arxiv.org/html/1601.01273) proves semiampleness of a nef divisor $D$ with $D^2\not\equiv0$ when $\rho(X)=2$ and $c_3(X)\neq0$. Apply this when also $D^3=0$. If $c_3\neq0$, the induced morphism is a fibration, so $s(X)\leq B_{\mathrm{fib}}$. If $c_3=0$, then $h^{1,1}=h^{2,1}=2$. Thus this entire subclass satisfies

$$
s(X)\leq\max\{B_{\mathrm{fib}},4\}.
$$

This deduction does not establish semiampleness in the zero-Euler-characteristic case; it bypasses that unresolved question for the purpose of Hodge boundedness.

A refinement at arbitrary Picard rank comes from [Liu–Svaldi, Theorem 1.3](https://arxiv.org/html/2010.12233). For a rational nef divisor $D$ with $\nu(D)=2$, let $S_1,\ldots,S_r$ be all prime divisors with $D|_{S_j}\equiv0$, and let $g_j=h^1(\widetilde S_j,\mathcal O_{\widetilde S_j})$ for a resolution. The theorem makes $D$ semiample unless

$$
\frac{c_3(X)}2=r-\sum_{j=1}^r g_j.
$$

The statement is Theorem 4.2 in the [published version](https://ems.press/content/serial-article-files/26684), versus Theorem 4.1 in the arXiv text. Taking its contrapositive, any nonfibered target threefold with such a divisor obeys

$$
h^{2,1}(X)=\rho(X)-r+\sum_{j=1}^r g_j.
$$

On an individual fiber, this equality leaves the irregularities uncontrolled: if there are no orthogonal surfaces, the two Hodge numbers are equal, while surfaces with large irregularity could contribute positively to $h^{2,1}$. The follow-up [exceptional-surface.md](exceptional-surface.md) closes this particular gap by passing to a very general deformation. It proves

$$
D\text{ nonsemiample},\quad\nu(D)=2
\quad\Longrightarrow\quad
2\leq h^{2,1}(X)\leq\rho(X).
$$

The argument retains nefness and non-effectivity of every positive multiple on a common very general fiber, then applies Wilson's classification of persistent nonmovable surfaces to obtain resolution irregularity at most one. Thus $e(X)<0$ forces any rational nef divisor of numerical dimension two to be semiample already on $X$. For $\rho\leq R$, this entire divisor class satisfies $s(X)\leq\max\{B_{\mathrm{fib}},2R\}$. The existence of the divisor remains an assumption; the proof supplies no such divisor on an arbitrary threefold.

## Failed implication and research direction

The heuristic that sufficiently large Picard rank forces a fibration, if proved with an absolute threshold, would bound $h^{1,1}$. It would not by itself bound $h^{2,1}$ on the class below that threshold. Algebraically,

$$
s(X)=2\rho(X)-\frac{e(X)}2,
$$

so a Picard-rank bound still needs a uniform lower bound on the Euler characteristic. Equivalently, it still needs an upper bound on $b_3$. Large complex-structure deformation dimension is not controlled by the number of divisor classes in any argument above.

The sharp research question left by this route is therefore: can one control $b_3$ for simply connected, nonfibered threefolds at bounded Picard rank that have no rational nef divisor of numerical dimension two on any allowed deformation or smooth Calabi–Yau birational model? The follow-up proves that such a divisor would force a fibration whenever $h^{2,1}>\rho$, but constructing it remains open here. Picard rank one, numerical dimension one with $c_2\cdot D=0$, and irrational nef boundaries remain outside this reduction.

The cover reduction is a completed deduction, not a resolution of the target. Its practical value is that future attempts may assume simple connectedness without losing the original global quantifier, and should concentrate on the part of the geometry where known fibration bounds do not apply.
