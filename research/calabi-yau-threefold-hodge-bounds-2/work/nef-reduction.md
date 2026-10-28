# Nef reduction for the Hodge bound

Date: 2026-10-28. Status: synthesis of inherited reductions, with the automorphism corollary derived below from the specified numerical semiampleness input and classical results. The unrestricted Hodge bound remains open. These deductions have not received a separate mathematical review.

Let $X$ be a smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. Write $C=\operatorname{Nef}(X)$ and $F_2=C\cap c_2(X)^\perp$. The effective cone $\operatorname{Eff}(X)$ below is the cone of finite nonnegative real combinations of effective integral divisor classes, **without taking its closure**.

## Provenance

The following comparison uses the old unit at commit `8fd695b`; it records scope and provenance without re-auditing its proofs.

* [Real nef nonvanishing](../../calabi-yau-threefold-hodge-bounds/work/real-nef-nonvanishing.md) already identifies rationalization of a numerically effective real nef class through log abundance and rational polytopes, and supplies an actual obstruction to replacing the nonclosed effective cone by its closure. The real-effective argument below makes that inherited reduction explicit; it is not a new nonvanishing theorem.
* [Chern-null polyhedral reduction](../../calabi-yau-threefold-hodge-bounds/work/chern-null-polyhedral-reduction.md) already uses birational $c_2$-contraction classification to exclude big Chern-null classes in its high-rank sector. [Chern-null facet fibration](../../calabi-yau-threefold-hodge-bounds/work/chern-null-facet-fibration.md) already proves its null-face codimension bound under rational-polyhedral and no-small-contraction hypotheses. The present note reorganizes those ideas into a bounded-sector criterion valid for rational, numerically effective, or real-big Chern-null classes; the original facet construction is not reproduced or claimed as new.
* [Strict Chern positivity](../../calabi-yau-threefold-hodge-bounds/work/strict-chern-cone-gap.md) already separates the rational-boundary gap from semiampleness and proves automorphism finiteness under strict positivity. The finite-kernel argument below is inherited standard reasoning. The supplied October semiampleness theorem now removes the positive-Chern requirement for rational nef divisors, while leaving the irrational-boundary gap intact.
* The spectral-radius-one construction and the resulting **infinite automorphism group, $\rho\le3$** boundedness corollary are the additional synthesis developed here. They are not stated in the four compared notes. This is a provenance distinction within that comparison, not a literature-priority claim or an assertion that the entire old archive was searched.

The old polyhedral note records a stronger derived conclusion than the directly cited Nikulin consequence below: a smooth simply connected target with $\rho>40$ and no small extremal contraction is fibered, without assuming polyhedrality, using its complete Type III numerical bridge and paired-prime elimination. That inherited conclusion retains its stated pending-review status. The shorter classical implication below does not replace it or reopen its already recorded branch.

## Main reduction

There is an absolute constant $B_0$ such that the target Hodge sum is at most $B_0$ whenever at least one of the following holds on $X$, or on a smooth projective Calabi–Yau threefold birational to $X$:

* There is a nonzero rational nef class $D$ with $D^3=0$.
* There is a nonzero real class in $C\cap\operatorname{Eff}(X)$ with cube zero.
* $F_2$ contains a nonzero rational class, or a nonzero class in $\operatorname{Eff}(X)$, or a big real class.
* $F_2\ne\{0\}$ and its real linear span is defined over $\mathbb Q$.
* $X$ has an infinite-order automorphism whose action on $N^1(X)$ has spectral radius one.
* $\rho(X)\le3$ and $\operatorname{Aut}(X)$ is infinite.

The same $B_0$ can be used for all these alternatives. It is the maximum of the Hodge bound for fibered Calabi–Yau threefolds and the Hodge bound for the classified birational $c_2$-contraction class. This is a reduction to bounded sectors, not a claim that every target satisfies an alternative.

## Actual semiampleness

The supplied [Numerical Semiampleness of Nef Adjoint Divisors](../input/openai/numerical-semiampleness/sections/introduction.tex), version 2026-10-03 at `openai/math` commit `1581d4c`, Theorem `thm:main` and Corollary `cor:cy`, applies to $(X,0)$. Every nef $\mathbb Q$-Cartier divisor $D$ therefore has a semiample $\mathbb Q$-Cartier numerical representative $L$.

On this particular class of varieties, $D$ itself is semiample. Indeed, $H^1(\mathcal O_X)=0$ gives $\operatorname{Pic}^0(X)=0$, and the numerically trivial subgroup of $\operatorname{Pic}(X)$ is then finite. After clearing the denominators of $D-L$, a further positive multiple is linearly trivial. A sufficiently divisible multiple of $D$ is consequently linearly equivalent to a generated multiple of $L$.

If $D\not\equiv0$ and $D^3=0$, the connected-fiber morphism defined by a divisible multiple has image dimension $\nu(D)\in\{1,2\}$. Thus $X$ is fibered. [Engel–Filipazzi–Greer–Mauri–Svaldi, Corollaries 1.2 and 8.3](https://arxiv.org/html/2507.00973v1#S8) give boundedness of this class and hence a uniform bound $B_{\mathrm{fib}}$ on its Hodge sums. No bound on the multiple defining the morphism is needed.

In particular, numerical semiampleness supplies an actual morphism once a rational nef null class is present; it does not assert that the real nef boundary contains such a class.

## A real effective class can be rationalized

Suppose $\alpha\in C\cap\operatorname{Eff}(X)$. Choose an effective real divisor $E$ representing $\alpha$, and choose $\epsilon>0$ rational sufficiently small that $(X,\epsilon E)$ is klt. The rational-polytope theorem for nef adjoints expresses

$$
\epsilon E=\sum_{j=1}^s a_j\Delta_j,
\qquad a_j>0,\quad\sum_j a_j=1,
$$

where every $\Delta_j$ is an effective rational klt boundary and $K_X+\Delta_j$ is nef. Since $K_X\sim0$, the $\Delta_j$ are nef. The precise rational decomposition is recalled in the supplied [log-abundance proof](../input/openai/log-abundance/sections/induction.tex), proof of Proposition `prop:inductive-reduction`, citing Birkar, Remark 3.1 and Proposition 3.2(3). The equivalent threefold cone statement is [Kawamata, Proposition 2.4](https://arxiv.org/pdf/alg-geom/9701006).

If $\alpha\ne0$, at least one $\Delta_j$ is numerically nonzero. If $\alpha^3=0$, all terms in the cubic expansion are nonnegative, since they are mixed intersections of nef classes. In particular,

$$
0=(\epsilon\alpha)^3\ge a_j^3\Delta_j^3\ge0
$$

for every $j$. Any numerically nonzero summand therefore produces a fibration by actual semiampleness.

If instead $c_2(X)\alpha=0$, Miyaoka's nonnegativity on nef classes gives

$$
0=\epsilon c_2(X)\alpha=\sum_j a_jc_2(X)\Delta_j,
\qquad c_2(X)\Delta_j\ge0.
$$

Every summand is consequently $c_2$-null. A nonzero summand supplies a rational point of $F_2$.

This argument requires numerical effectivity in the nonclosed cone. Replacing $\operatorname{Eff}(X)$ by its closure would remove the essential finite-support hypothesis and is not justified.

## The second Chern face

Let $D\ne0$ be a rational nef $c_2$-null class. If $D^3=0$, the previous argument applies. Otherwise $D$ is big and its semiample contraction is birational. It is a $c_2$-contraction in the sense of [Oguiso–Sakurai, Theorems 3.3 and 3.4](https://arxiv.org/pdf/math/9909175). Their classification includes the identity case with $c_2(X)=0$, the two simply connected birational models, and the finite étale quotients in the nonsimply connected case. These form a class with a uniform Hodge bound $B_{\mathrm{bir},c_2}$. In particular, simple connectedness is not being silently imposed.

There are two useful extensions.

First, a big real class belongs to $\operatorname{Eff}(X)$ by Kodaira's lemma. A real nef big class in $F_2$ is therefore already covered by the finite-support argument. Equivalently, the local rational polyhedrality of $C\cap\operatorname{Big}(X)$ produces a rational nef big point in the same rational $c_2$-hyperplane. Local rational polyhedrality is the standard result recalled in [Kawamata, Theorem 1.9](https://arxiv.org/pdf/alg-geom/9701006).

Second, any nonzero convex cone has nonempty relative interior in its real span. If $\operatorname{span}_{\mathbb R}F_2$ is a rational vector space, rational points are dense in that span, so $F_2$ contains a nonzero rational point. No polyhedrality assumption is needed for this argument.

Thus one may set

$$
B_0=\max\{B_{\mathrm{fib}},B_{\mathrm{bir},c_2}\}.
$$

## An automorphism of spectral radius one

Suppose $g\in\operatorname{Aut}(X)$ has infinite order and spectral radius one on $N^1(X)$. Its action there also has infinite order. To see this, an automorphism acting trivially on numerical divisor classes preserves a fixed ample line bundle after taking a fixed tensor power killing the finite numerical kernel of $\operatorname{Pic}(X)$. The corresponding polarized automorphism group is finite: it is an algebraic group of finite type and has zero tangent space because $H^0(T_X)\simeq H^0(\Omega_X^2)=0$.

All eigenvalues of $g^*$ have absolute value one, since its matrix is integral with determinant $\pm1$. Kronecker's theorem makes them roots of unity. Replace $g$ by a positive power so that

$$
T=g^*=I+N,
\qquad N\ne0\text{ nilpotent}.
$$

Let $r\ge1$ be maximal with $N^r\ne0$, and choose an integral ample class $H$ for which $N^rH\ne0$. Such a choice exists because the ample cone is open. For every positive integer $n$,

$$
T^nH=\sum_{k=0}^r\binom nkN^kH.
$$

The left side is ample. Consequently

$$
\frac{T^nH}{n^r}\longrightarrow\frac{N^rH}{r!}
$$

is nef and nonzero. Put $D=N^rH$, an integral nef class. Automorphisms preserve both the cubic and the Chern functional, so

$$
\left(\frac{T^nH}{n^r}\right)^3=\frac{H^3}{n^{3r}}\longrightarrow0,
\qquad
c_2(X)\frac{T^nH}{n^r}=\frac{c_2(X)H}{n^r}\longrightarrow0.
$$

Thus $D^3=0$ and $c_2(X)D=0$. Actual semiampleness gives a fibration and the bound $B_{\mathrm{fib}}$. This argument is uniform in the Picard number and in the size of the nilpotent block. It does not require a cone conjecture.

## Infinite automorphism group in Picard number at most three

Assume $\rho(X)\le3$ and $\operatorname{Aut}(X)$ is infinite. Its image in $\operatorname{GL}(N^1(X)_{\mathbb Z})$ is infinite, by the finite-kernel argument. An infinite subgroup of an integral general linear group contains an element of infinite order, since the level-three principal congruence subgroup is torsion-free and has finite index. Choose such an automorphism $g$.

The spectral-radius-one case was just handled. In the other case, cone Perron–Frobenius gives nef eigenclasses $u,v\ne0$ with

$$
g^*u=\lambda u,\qquad g^*v=\mu^{-1}v,
\qquad\lambda>1,\quad\mu>1.
$$

Here $v$ is obtained by applying the same theorem to $g^{-1}$; its spectral radius exceeds one because the integral action has determinant $\pm1$. Invariance of $c_2$ gives $c_2u=c_2v=0$. The two vectors are linearly independent, because their eigenvalues differ.

If $c_2\equiv0$, the classified identity-contraction case applies. Otherwise its kernel has dimension at most two. The cone generated by $u,v$ is two-dimensional and lies in that rational kernel. This forces $\rho=3$, and the relative interior of that cone contains a rational point of $F_2$. The Chern-face argument therefore gives $B_0$.

Positive entropy alone has not been used to infer a preserved fibration. Primitive positive-entropy automorphisms in the birational $c_2$-contraction class are compatible with the argument. [Oguiso's 2024 report, Question 0.9 and Proposition 0.11](https://arxiv.org/html/2407.17297v1), isolates the higher-rank rationality issue separately from semiampleness; the supplied input removes only the latter obstacle in that formulation.

## Picard number and birational scope

[Nikulin–Shokurov, Theorem 0.1](https://arxiv.org/pdf/alg-geom/9401010v2), gives a small extremal ray or a nonzero real nef cube-zero class when $\rho>40$. Theorem 0.1′ gives a rational cube-zero class if the nef cone is finite polyhedral and there is no small extremal ray. With actual semiampleness, the latter class is fibered. Hence

$$
X\text{ nonfibered},\quad C\text{ finite polyhedral},\quad
X\text{ has no small extremal ray}
\quad\Longrightarrow\quad\rho(X)\le40.
$$

This is a Picard bound for the stated sector, and does not bound its middle Hodge number. The real class in the unrestricted form of Nikulin–Shokurov cannot automatically be substituted into a theorem about rational divisors.

All the preceding Hodge bounds pass to smooth projective Calabi–Yau threefolds birational to an eligible model: birational smooth Calabi–Yau threefolds have the same Hodge numbers. The numerical cubic and the $c_2$ functional need not be transported unchanged across a flop. In particular the automorphism argument applies to an actual biregular automorphism on one smooth model, not to an arbitrary birational selfmap of the original model.

## Remaining obstruction

Remove the sectors of the main reduction, including their smooth birational saturation. On every remaining smooth model the following necessary constraints hold. This list describes the present direct deductions; the stronger inherited high-rank result recorded under Provenance can reduce the remainder further within its hypotheses.

* Every numerically nonzero rational nef class is big.
* Every nonzero real nef cube-zero class lies outside $\operatorname{Eff}(X)$.
* $F_2\cap\operatorname{Eff}(X)=\{0\}$, and every class in $F_2$ has cube zero.
* If $F_2\ne\{0\}$, its real span is irrational and $\dim F_2\le\rho(X)-2$.
* There is no infinite-order biregular automorphism of spectral radius one. If $\operatorname{Aut}(X)$ is infinite, then $\rho(X)\ge4$ and $\dim F_2\ge2$.

The last dimension bound follows from the two nef eigenclasses of an infinite-order positive-entropy element. These necessary constraints do not yield a uniform Hodge estimate. In particular Picard number one, where the nef cone is a single ample ray and every nef divisor is already semiample, remains completely compatible with this residual sector. A general estimate must still control the ample-volume or middle-cohomology problem there, or supply a transition to a bounded sector with controlled Hodge change.
