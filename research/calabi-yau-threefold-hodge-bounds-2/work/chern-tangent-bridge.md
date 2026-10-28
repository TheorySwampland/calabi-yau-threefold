# Tangent normalization and the retained Hodge problem

Date: 2026-10-28. Starting state: `7c2b350`. Status: completed theorem-application batch. The deductions below delimit the tangent-incidence route; they do not prove an absolute Hodge bound or extend a smooth very-ample theorem to the nonstandard nef model. New deductions await separate mathematical review. No supplied existence theorem was independently audited.

## Applicable statement

Let $X$ be a smooth strict projective Calabi–Yau threefold and let $A$ be very ample. Put $d=A^3$, $c=c_2(X)A$, $e=c_3(X)$, and use the complete embedding in $\mathbf P^N$.

[Kanazawa, *Chern bounds and tangent geometry of polarized Calabi–Yau threefolds*, arXiv:2609.17513v2](https://arxiv.org/html/2609.17513v2), Corollary 5.18, gives

$$
\tau_{\rm tan}\le240\quad(N\ge7),\qquad
\tau_{\rm tan}\le662\quad(N\ge6).
\tag{1}
$$

This is the degree of a generically finite map from the **sixfold** $\mathbf P(J^1(A)^*)$ to the tangent variety. Its target is not asserted to be rationally connected.

Theorem 7.1 and Corollary 7.5 give more for $m\ge2$: the corresponding tangent-incidence morphism

$$
q_m:\mathcal T_m:=\mathbf P(J^1(mA)^*)\longrightarrow\operatorname{Tan}(X,mA)
$$

is the finite birational normalization. For $m\ge3$ it is bijective, and the tangent variety is non-Cohen–Macaulay. The conormal restrictions in Propositions 6.1, 6.5, and 6.6 additionally require the specified quadratic equations; they do not produce a smooth embedding of the nef contraction.

## The normalization retains the source

Let $p:\mathcal T_m\to X$ be the projective-bundle projection. The projective-bundle theorem gives, as rational Hodge structures,

$$
H^k(\mathcal T_m,\mathbf Q)
\simeq\bigoplus_{i=0}^{3}H^{k-2i}(X,\mathbf Q)(-i).
\tag{2}
$$

Since $H^1(X,\mathbf Q)=0$, this implies

$$
\boxed{H^3(\mathcal T_m,\mathbf Q)\simeq H^3(X,\mathbf Q),\qquad
h^{2,1}(\mathcal T_m)=h^{2,1}(X),\qquad
h^{1,1}(\mathcal T_m)=h^{1,1}(X)+1.}
\tag{3}
$$

For $m\ge3$, the finite bijective normalization is a homeomorphism on the associated compact complex spaces. Its pullback is therefore also an isomorphism on rational cohomology and, by functoriality, on mixed Hodge structures. In particular, the tangent variety's cohomology is pure and retains the same groups in (3).

The maximal rationally connected quotient gives another exact obstruction. The fibers of $p$ are $\mathbf P^3$, while $X$ is not uniruled because $K_X\sim0$. Thus $p$ is the maximal rationally connected fibration up to birational equivalence. Since $q_m$ is birational for $m\ge2$, the tangent variety has maximal rationally connected base birational to $X$. It is consequently not rationally connected. The universal normalization construction therefore preserves the unresolved base rather than supplying a rationally connected quotient of it.

There is also a direct anticanonical obstruction. Set $\xi=c_1(\mathcal O_{\mathcal T_m}(1))$ and $\eta=p^*(mA)$. The jet sequence gives $\det J^1(mA)=\mathcal O_X(4mA)$, so

$$
K_{\mathcal T_m}=4\eta-4\xi.
$$

Proposition 5.5 of Kanazawa gives $\operatorname{vol}(\xi-\eta)=0$. Hence

$$
\boxed{\operatorname{vol}(-K_{\mathcal T_m})=0.}
\tag{4}
$$

In particular, the smooth normalization is not weak Fano. Applying Fano boundedness directly to this sixfold is unavailable.

## Numerical consequence and limitation

Combining Proposition 5.11 with the already-used inequality $e\ge-6c$ gives the linear polarized sum estimate

$$
\boxed{h^{1,1}(X)+h^{2,1}(X)
\le\frac{4d+14c}{3}-2.}
\tag{5}
$$

Indeed, the sum is $2h^{1,1}-e/2$, while $h^{1,1}\le(4d+5c)/6-1$. This controls the sum with a polarization parameter, but still has a term linear in $d$. For an ample minimum $H$, taking the very ample class $A=10H$ gives

$$
h^{1,1}+h^{2,1}\le\frac{4000V+140c_2(X)H}{3}-2.
$$

The sublinear Chern feedback does not remove the leading $V$ term. No application of (5) to a merely nef minimum is asserted here.

The asymptotic tangent gap does not furnish a substitute. For any fixed $(X,A)$, Corollary 7.5 gives

$$
d_m=m^3d,\qquad c_m=mc,\qquad
\deg\operatorname{Tan}(X,mA)=20m^3d-6mc-e.
$$

Consequently $c_m/d_m\to0$ and $\deg\operatorname{Tan}(X,mA)/d_m\to20$ for every such source, including sources without an abelian cover. Thus a dimension-only positive gap below the relative tangent-degree ceiling cannot characterize the nonabelian case. These multiples need not be minimum selectors; this observation does not negate possible extra consequences of minimum selection, but those consequences are not supplied by the tangent theorem.

The unused universal tangent-degree bound (1) and the normalization theorem therefore supply no absolute Hodge control in the remaining $c_2H/V\to0$ sector. Extending the smooth Chern inequality to the nef contraction requires its own treatment of singularities and crepant exceptional contributions; the tangent-normalization construction does not perform that extension.
