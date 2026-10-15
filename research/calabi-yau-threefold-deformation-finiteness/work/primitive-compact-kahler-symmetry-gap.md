# A compact Kähler obstruction to nearby circle-invariant metrics

Date: 2026-10-16. Batch 36. Status: complete derivation of the averaging estimate and its stated corollaries; applicability to the diameter-unbounded strict compact sequence remains open.

## 1. The new quantitative bridge

Let $(M^{2n},g,J,\omega)$ be a closed connected Kähler manifold with $c_1(M,J)=0$ in real cohomology and $b_1(M)=0$. Write $D=\operatorname{diam}_g M$. There is a dimensional constant $c_n>0$ with the following property.

Suppose a smooth Riemannian metric $h$ satisfies

$$
e^{-a}g\leq h\leq e^a g,
\qquad
\|\nabla^h-\nabla^g\|_{L^\infty(g)}\leq b,
\qquad 0<a\leq1.
$$

If $h$ has a nontrivial global isometric circle action, then

$$
\boxed{\sqrt a+Db\geq c_n.}
$$

In particular, if $a\leq\delta$ and $b\leq\delta$, such an invariant metric must satisfy

$$
\boxed{\delta\geq\frac{c'_n}{1+D}}
$$

for another dimensional constant $c'_n>0$. This is an explicit lower bound, not a claim that its order is optimal.

The argument requires a **global circle action**. It does not convert a local or mixed nilpotent structure into one. Neither Ricci-flatness nor $b_2=1$ is needed for this proposition; the relevant properties of the reference form are its parallelness, harmonicity, and vanishing first Chern class.

## 2. Averaging the Kähler form: the full estimate

Assume $S^1$ acts by $h$-isometries. Use normalized Haar measure and define

$$
\bar\omega=\int_{S^1}A^*\omega\,dA,
\qquad
\beta=\bar\omega-\omega.
$$

The form $\bar\omega$ is closed and invariant. Every $A$ is isotopic to the identity, so $[A^*\omega]=[\omega]$ and $[\bar\omega]=[\omega]$.

### 2.1. A normalized integral bound without a volume lower bound

Since $\omega$ is $g$-harmonic and $A^*\omega-\omega$ is exact,

$$
\langle\omega,A^*\omega-\omega\rangle_{L^2(g)}=0.
$$

Consequently

$$
\|A^*\omega-\omega\|_{L^2(g)}^2
=\|A^*\omega\|_{L^2(g)}^2-\|\omega\|_{L^2(g)}^2.
$$

The comparison of $g$ and $h$, together with $A^*h=h$, gives

$$
|dA(v)|_g\leq e^a|v|_g.
$$

With the usual convention $|\omega|_g^2=n$, it follows pointwise that $|A^*\omega|_g^2\leq ne^{4a}$. Thus

$$
\frac{\|A^*\omega-\omega\|_{L^2(g)}^2}
{\operatorname{Vol}_g M}
\leq n(e^{4a}-1)
\leq C_n a.
$$

Jensen's inequality for the Haar average yields

$$
\frac{\|\beta\|_{L^2(g)}^2}{\operatorname{Vol}_g M}
\leq C_n a.
$$

There is therefore a point $y\in M$ with $|\beta(y)|_g\leq C_n\sqrt a$. No injectivity-radius or total-volume lower bound was used.

### 2.2. A derivative bound from the connection error

Put $B=\nabla^h-\nabla^g$. Since $\nabla^g\omega=0$,

$$
\|\nabla^h\omega\|_{L^\infty(h)}\leq C_n b,
$$

where the uniform comparison of $g$ and $h$ for $a\leq1$ is absorbed in $C_n$. An $h$-isometry preserves the Levi-Civita connection of $h$, so

$$
\nabla^h(A^*\omega)=A^*(\nabla^h\omega).
$$

Pullback preserves the $h$-norm, and changing the connection back to $\nabla^g$ adds the term $B*(A^*\omega)$, whose norm is also bounded by $C_n b$. Therefore

$$
\|\nabla^g(A^*\omega-\omega)\|_{L^\infty(g)}
\leq C_n b,
\qquad
\|\nabla^g\beta\|_{L^\infty(g)}\leq C_n b.
$$

Join $y$ to any $x$ by a minimizing $g$-geodesic of length at most $D$ and compare $\beta$ by parallel transport. This proves

$$
\boxed{\|\bar\omega-\omega\|_{L^\infty(g)}
\leq C_n(\sqrt a+Db).}
$$

The estimate remains valid for averaging over any compact connected group of $h$-isometries.

### 2.3. The symplectic and Hamiltonian contradiction

If the right side is smaller than a suitable dimensional constant, every form in the straight path

$$
\omega_t=\omega+t\beta,\qquad 0\leq t\leq1,
$$

is nondegenerate: the endomorphism defined by $\omega^{-1}\beta$ has operator norm less than one. The forms are closed and cohomologous. In particular, $\bar\omega$ is symplectic, and the path gives

$$
c_1(M,\bar\omega)=c_1(M,\omega)=0.
$$

The equality of first Chern classes follows from the symplectic path, rather than from equality of cohomology classes alone.

Let $K$ generate the nontrivial circle action. Invariance and closedness imply $d(\iota_K\bar\omega)=0$. Since $b_1(M)=0$, there is a global moment map $\mu$ with $d\mu=\iota_K\bar\omega$. Thus the circle action is Hamiltonian.

A closed symplectic manifold with $c_1=0$ admits no nontrivial Hamiltonian circle action. A precise primary source is [Cho–Kim–Suh, Theorem 1.3(2) and Proposition 1.5](https://arxiv.org/pdf/1207.4977#page=4): a Hamiltonian circle action gives an invariant symplectic sphere on which $c_1$ pairs positively.

One can also see the obstruction through equivariant cohomology. Equivariant formality in degree two implies that an equivariant first Chern class whose ordinary class is zero is a constant multiple of the generator $u\in H^2(BS^1)$. Hence the sum of isotropy weights is the same at all fixed components. At a minimum and a maximum of a nonconstant moment map these sums have opposite signs, a contradiction.

This proves $\sqrt a+Db\geq c_n$. To obtain the one-parameter bound, choose $c'_n>0$ so small that $C_n(\sqrt{c'_n}+c'_n)$ lies below the symplectic threshold. If $\delta<c'_n/(1+D)$, then both $\sqrt a\leq\sqrt{c'_n}$ and $Db\leq c'_n$, giving the contradiction.

## 3. A precise globalization theorem that can be used

The following source provides a genuine global action under stated hypotheses; no appeal to Einstein analyticity is involved.

[Petrunin–Tuschmann, Theorem 1.1 and the paragraph following Remark 1.2, pp.741–742](https://anton-petrunin.github.io/papers/pt-finiteness.pdf#page=6), give:

* For $m\geq2$, $D>0$, and $\varepsilon>0$, there is $v(m,D,\varepsilon)>0$. A compact connected $m$-manifold with $|\sec_g|\leq1$, $\operatorname{diam}_g M\leq D$, and $\operatorname{Vol}_g M<v(m,D,\varepsilon)$ has a pure positive-rank $N$-structure and an invariant smooth metric $h$ satisfying

    $$
    e^{-\varepsilon}g<h<e^\varepsilon g,
    \qquad |\nabla^h-\nabla^g|<\varepsilon.
    $$

* A pure $N$-structure on a simply connected manifold is induced by a global torus action.

The quoted existence theorem has **no hypothesis on $\pi_2$**. Conditions involving finite second homotopy groups occur in the paper's subsequent finiteness results, not in Theorem 1.1.

The averaging proposition therefore gives the following corollary. For every $n$ and $D>0$, there exists $v_{\mathrm{CY}}(n,D)>0$ such that a closed simply connected Kähler $2n$-manifold with

$$
c_1(M)=0,\qquad |\sec_g|\leq1,\qquad
\operatorname{diam}_g M\leq D
$$

satisfies

$$
\operatorname{Vol}_g M\geq v_{\mathrm{CY}}(n,D).
$$

Indeed, choose $\varepsilon<c'_n/(1+D)$ and take $v_{\mathrm{CY}}=v(2n,D,\varepsilon)$. If volume were smaller, the cited pure structure would yield a nontrivial global torus action preserving $h$. Any nontrivial circle subgroup contradicts Section 1.

For finite $\pi_1$, a pure structure lifts to the compact simply connected universal cover and hence to a global torus action there. The same estimate then involves the **diameter of that cover**. This note does not replace it by the downstairs diameter or assume a uniform bound on the covering degree.

The bounded-diameter threshold in Petrunin–Tuschmann is not available uniformly when $D\to\infty$. General local collapse, including mixed-rank structures, supplies neither the quoted global action nor a relation forcing $\varepsilon(1+D)\to0$.

## 4. What Einstein analyticity does and does not extend

There is a separate exact statement.

**Proposition.** A closed connected Ricci-flat Riemannian manifold with finite fundamental group has no nonzero local Killing-vector-field germ.

By [DeTurck–Kazdan, Theorem 5.2](https://www.numdam.org/article/ASENS_1981_4_14_3_249_0.pdf#page=11), the metric is real analytic in harmonic coordinates. Lift a germ to the compact simply connected universal cover. [Nomizu's extension theorem](https://doi.org/10.2307/1970148) extends it to a global Killing field there; a precise statement is also printed as [Chruściel, Theorem 2.1](https://homepage.univie.ac.at/piotr.chrusciel/papers/chrusciel/ChruscielAnalyticRigidityCMP.pdf#page=5).

For a Killing field $X$ on a compact Ricci-flat manifold, the integrated Bochner identity gives $\int|\nabla X|^2=0$. Thus $X$ is parallel. Its dual on the simply connected cover is an exact harmonic one-form and vanishes. The original germ was therefore zero.

This proposition does not require irreducible $SU(3)$ holonomy. Finite $\pi_1$ ensures that the universal cover is compact; $b_1(M)=0$ alone would not justify this step. A field defined on a local covering is also covered by the argument, since one can restrict it to an evenly covered open set and obtain a Killing germ downstairs.

Analytic extension applies to an exact solution of $\mathcal L_Xg=0$. It does not extend a field merely because $\mathcal L_Xg$ is small. In particular, if $h$ is a nearby invariant metric, the equality $\mathcal L_Xh=0$ does not make $X$ a Killing field for $g$.

This distinction is explicit in [Cheeger–Fukaya–Gromov, Theorems 1.3 and 1.7](https://www.ihes.fr/~gromov/wp-content/uploads/2018/08/384.pdf#page=7): the nilpotent fields preserve a nearby metric. Their Open Problem 1.10 asks whether the approximating metric can remain Kähler or Einstein when the original metric is. A positive-dimensional limiting deck group may likewise act exactly on a limit without supplying any exact local Killing germ for a finite-stage compact Ricci-flat metric.

## 5. A published Ricci-flow upgrade and its quantitative limitation

[Huang–Rong–Wang, Theorem 5.1, pp.17–20](https://sigma-journal.com/2020/123/sigma20-123.pdf#page=17), gives a conditional upgrade for a closed Ricci-flat Kähler metric $\bar g$ with $|\sec_{\bar g}|\leq1$. It uses

$$
\beta(\bar g)=\frac{\operatorname{Vol}_{\bar g}M}{\eta_3(\bar g)},
\qquad
\Psi_{\mathrm{CFG}}(\eta_3(\bar g)\mid 2n)
\leq\frac12\eta_2(\bar g),
$$

where $\eta_2(\bar g)$ is a Ricci-flow stability radius. If $\beta(\bar g)<1$, the stated conclusion is another Ricci-flat Kähler metric, possibly with a different complex structure, invariant under a positive-rank nilpotent structure, with a torus submersion onto a Ricci-flat orbifold. The construction evolves an invariant approximating metric by Ricci flow. The constants depend on the full background metric.

For finite $\pi_1$, the exact proposition in Section 4 forbids the invariant Ricci-flat conclusion on the same manifold. Thus this published implication gives $\beta(\bar g)\geq1$ in that class. It supplies no uniform positive lower bound for $\eta_3(\bar g)$ along a varying sequence.

There is also a necessary gauge qualification when using the paper's Theorem 5.2. Its literal fixed-coordinate assertion that arbitrary $C^0$-close metrics flow to a $C^k$-close metric cannot hold without accounting for diffeomorphisms: take Ricci-flat pullbacks $\phi_i^*\bar g$ with $d\phi_i\to I$ but oscillating higher derivatives. They are $C^0$-close, can be $C^k$-far, and their Ricci flows are stationary. This observation does not settle the paper's invariant-metric existence conclusion; it prevents importing a literal fixed-gauge estimate from that intermediate statement. The averaging proof above is independent of this issue.

## 6. The remaining interface in the strict compact problem

The new obstruction is effective if a collapse construction supplies a global circle-invariant metric $h_i$ and errors $a_i,b_i$ satisfying

$$
\sqrt{a_i}+\operatorname{diam}(M_i,g_i)b_i\longrightarrow0.
$$

For a proven pure structure on a finite cover, use that cover's diameter. This is a concrete sufficient condition, distinct from exact Einstein symmetry or a Ricci-flow stability radius.

The currently stated data $|\mathrm{Rm}|\leq1$, $b_1=0$, $b_2=1$, and $c_2H=12$ do not by themselves provide the needed globalization, diameter-error estimate, or a uniform stability radius in the cited theorems. A bound on ordinary Kähler periods does not control those quantities automatically. In particular, local circle fields for an approximating metric cannot be fed into Nomizu's theorem for the original metric.

One simple analytic warning is that a qualitative absence of Killing fields is not a uniform coercivity estimate. On a compact Ricci-flat manifold,

$$
\int|\mathcal L_Xg|^2
=2\int|\nabla X|^2+2\int(\operatorname{div}X)^2.
$$

For a scalar eigenfunction $\Delta f=\lambda f$ with the nonnegative Laplacian and $X=\nabla f$, the ratio is

$$
\frac{\|\mathcal L_Xg\|_{L^2}^2}{\|X\|_{L^2}^2}=4\lambda.
$$

Thus exact nonexistence alone says nothing about a lower bound for the error of almost-Killing fields when low eigenvalues are uncontrolled. The global averaging estimate instead records the particular geometric price, through diameter, for converting almost invariance into an invariant symplectic form.
