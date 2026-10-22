# Curve-center propagation and a covering-degree bound

Date: 2026-10-22. Status: new deductions with complete arguments below, pending independent review. The curve-center argument closes the remaining exceptional-evaluation branch of the genus-two jet reduction. Its main general consequence is a section-multiplicity bound from any covering family on a smooth projective threefold of Picard number one. No uniform covering degree, primitive volume, or Hodge bound is proved.

## Result

Let $X$ be a smooth projective threefold with $\rho(X)=1$, and let $L$ be its primitive ample numerical generator. Suppose an algebraic family of integral curves covers $X$, and its general member has $L$-degree $e$. At a very general point $x$, put

\[
 \mu(L;x)=\sup_{k\geq1,\ 0\ne s\in H^0(X,kL)}
 \frac{\operatorname{ord}_x(s)}k.
\]

Then

\[
 \boxed{\mu(L;x)\leq3e,
 \qquad L^3\leq27e^3.}
\tag{1}
\]

No condition on the geometric genus or canonical bundle is imposed in (1). In the case where a horizontal exceptional divisor of the normalized evaluation maps onto a curve, the argument gives the sharper estimate

\[
 \boxed{\mu(L;x)\leq2e+1.}
\tag{2}
\]

For the strict Calabi–Yau class, write $d=L^3$ and $v=d^{1/3}$. Combining (1) with the accepted moving-jet estimate gives

\[
 \boxed{\mu(L;x)\leq\max\{v+6,rv\},
 \qquad r(r-1)^2=108,\quad r>1.}
\tag{3}
\]

Here $r\approx5.451118$. For every integer $d\geq3$, the right side in (3) is $rv$. For $d=2$ it is $v+6$, and for $d=1$ it is $7$.

## The good normalization family

Choose a two-dimensional covering subfamily in the image of the original family in the Chow space. A general complete intersection in a projective parameter compactification supplies such a subfamily. After a finite parameter extension if necessary, normalization and restriction to a nonempty parameter open give

\[
 Y\xrightarrow{p}X,\qquad q:Y\longrightarrow T,
 \qquad\dim T=2,
\tag{4}
\]

with $Y,T$ smooth, $q$ smooth and proper with connected curve fibres, and $p$ dominant and generically finite. Each fibre $F_t$ is the normalization of the corresponding integral image $C_t$. The parameter map to the space of image curves is generically finite: a positive-dimensional parameter subfamily contains a positive-dimensional set of distinct image curves. This faithfulness condition is retained through the finite parameter extension.

Restrict further so that no whole fibre $F_t$ is contained in the ramification locus of $p$. Thus $p$ is unramified at the generic point of every remaining fibre, although it may have ramification or positive-dimensional fibres elsewhere. All $C_t$ have the same positive integer degree $e$.

The point-to-curve propagation lemma in [jet-center-incidence.md](jet-center-incidence.md) applies under precisely these conditions, without quasi-finiteness at a chosen point. For $s\in H^0(X,kL)$ and any two points $z,w\in C_t$,

\[
 \operatorname{ord}_w(s)\geq\operatorname{ord}_z(s)-ke.
\tag{5}
\]

It follows by applying the normal-coefficient lemma on the complete fibre $F_t$, whose normal bundle in $Y$ is trivial. Generic unramifiedness transfers order along $F_t$ back to order along $C_t$. Closedness of the multiplicity locus then includes all points of the image curve, including singular points and exceptional-evaluation images.

## A surface swept from a point of the exceptional image

Suppose a $q$-horizontal prime divisor $E\subset Y$ belongs to the non-quasi-finite locus of $p$, and its image is an integral curve $B\subset X$. Since $\dim E=\dim T=2$, the dominant map $q|_E$ is generically finite.

For a general point $b\in B$, choose an irreducible component of $E_b=E\cap p^{-1}(b)$ whose general point lies in the generically finite locus of $q|_E$. Its image $T_b\subset T$ is an integral curve. Every member indexed by $T_b$ contains $b$. Faithfulness implies that they are not all the same image curve. Therefore the closure of their union is an integral surface

\[
 S_b=\overline{\bigcup_{t\in T_b}C_t}\subset X.
\tag{6}
\]

Indeed, the universal family over $T_b$ is integral after reduction and has dimension two; its image cannot have dimension one while containing a one-dimensional set of distinct integral curves. Consequently $S_b$ is a prime Cartier divisor on the smooth threefold $X$.

For a general point $x\in X$, choose a good member $C_{t_x}$ through $x$ and a point of $E\cap F_{t_x}$ in the preceding general locus. Its image is a point $b\in B$, and $C_{t_x}$ belongs to the selected family over $T_b$. Such choices are possible because $E\to T$ is dominant and generically finite, while the good family covers $X$.

Let $m=\operatorname{ord}_x(s)$. Propagate first along $C_{t_x}$ to $b$, and then along all members in $T_b$. Equation (5) gives

\[
 \operatorname{ord}_y(s)\geq m-2ke
 \qquad\text{for a dense set of }y\in S_b.
\tag{7}
\]

If $m\leq2ke$, the desired estimate is already true. Otherwise set $a_0=m-2ke>0$. Closedness of the multiplicity locus, or evaluation at a general smooth point of $S_b$, shows that the divisor of $s$ contains $S_b$ with coefficient at least $a_0$.

Write $S_b\equiv aL$ in the free numerical divisor lattice. Since $L$ is primitive and $S_b$ is a nonzero effective divisor,

\[
 a\in\mathbf Z_{\geq1}.
\]

The divisor $\operatorname{div}(s)-a_0S_b$ is effective. Intersecting with $L^2$ gives

\[
 0\leq(k-a_0a)d,
 \qquad a_0\leq\frac{k}{a}\leq k.
\tag{8}
\]

Combining this with the definition of $a_0$ yields

\[
 m\leq2ke+k.
\]

This proves (2). The surface and its numerical coefficient may depend on the chosen curve and point. Only the uniform integral lower bound $a\geq1$ is used. No smoothness or normality of $S_b$ is required.

## Exhaustion of the evaluation alternative

The preceding argument combines with the two established cases to prove (1).

* If a horizontal exceptional divisor maps to a point, every general curve contains that point. The two-link result in [genus-two-point-evaluation.md](genus-two-point-evaluation.md) gives $\mu\leq2e$.
* If a horizontal exceptional divisor maps to a curve, the surface argument gives $\mu\leq2e+1\leq3e$, since $e$ is a positive integer.
* If there is no horizontal exceptional divisor, evaluation is quasi-finite after restricting the parameter. To see this, its non-quasi-finite locus is a closed proper subset of the threefold $Y$. A component of dimension at most one cannot dominate $T$, and a two-dimensional component dominating $T$ would be a horizontal exceptional divisor. Properness of $q$ permits removal of all their images in $T$. The quasi-finite evaluation result in [jet-center-incidence.md](jet-center-incidence.md) then gives $\mu\leq3e$.

For a dominant generically finite morphism between threefolds, a divisor lying generically in the non-quasi-finite locus has image of dimension at most one. Hence the first two cases exhaust the possible horizontal exceptional divisors. Multiple evaluation degrees are allowed in all three cases.

Finally, the asymptotic jet dimension count gives $d^{1/3}\leq\mu(L;x)$. Together with the established upper bound this yields $d\leq27e^3$ and completes (1).

## Closure of the genus-two branch

For $d\geq2$, the accepted genus-two reduction begins with

\[
 \mu(L;x)>\left(1+\frac6{\sqrt[3]2}\right)v
\]

and produces a covering family with

\[
 e<2^{2/3}v.
\]

Equation (1) would give

\[
 \mu(L;x)\leq3e<3\cdot2^{2/3}v
 =\frac6{\sqrt[3]2}v,
\]

a contradiction. Thus the genus-two alternative is excluded in full, without using its Jacobian budget or classifying either exceptional valuation. Arbitrary genus-two covering families remain possible; it is their occurrence with the simultaneous high-jet and small-degree inequalities that is excluded.

## Optimizing the jet gap

The degree estimate of the accepted moving-kernel lemma does not require the genus bound. Let $\mu=\mu(L;x)$ and assume $\mu>v+6$. Choose

\[
 2<\delta<\frac{\mu-v}{3}
\]

and a first level $\tau_0>v$ such that $\tau_0+3\delta<\mu$. The four full jet kernels are nonzero after taking a sufficiently divisible section degree, and the lowest kernel has a positive-dimensional base component by the accepted degree estimate. These are the same inputs used in [accepted-semiampleness-polarization-gap.md](accepted-semiampleness-polarization-gap.md).

The accepted moving-kernel lemma produces a covering family of components. A surface component $V\equiv aL$ would satisfy $a\leq2/\delta<1$, impossible. Therefore the components are curves with

\[
 e\leq\frac{4d}{\delta^2}.
\]

Apply the genus-independent bound (1). It gives

\[
 \mu\leq3e\leq\frac{12d}{\delta^2}.
\]

Letting $\delta$ increase to $(\mu-v)/3$ yields

\[
 \boxed{\mu(\mu-v)^2\leq108d
 \qquad\text{whenever }\mu>v+6.}
\tag{9}
\]

The covering family may change with $\delta$; the numerical inequality is uniform and therefore survives the limit. Finiteness of $\mu$ is already supplied by the scalar bound in [jet-center-incidence.md](jet-center-incidence.md).

The function $u\mapsto u(u-1)^2$ is strictly increasing for $u>1$. Dividing (9) by $d=v^3$ proves (3). To check the stated range $d\geq3$ without a decimal approximation, put $u_0=1+6/\sqrt[3]3$. Then

\[
 u_0(u_0-1)^2=72+\frac{36}{3^{2/3}}<108,
\]

so $r>u_0$. For $v\geq\sqrt[3]3$, this gives $rv>v+6$.

## Scope of the progress

The normal-coefficient lemma, the fixed-point chain, and the swept-surface argument control all exceptional-evaluation configurations relevant to a covering family on a Picard-one threefold. The optimized scalar estimate improves the numerical constant in front of $d^{1/3}$, but both its lower and upper bounds still have this same scale. The argument does not force $d$ or $e$ to be uniformly bounded.

The remaining issue for the original Hodge problem is therefore not the genus-one/two exceptional incidence described in the preceding notes. It is a geometric mechanism that bounds a covering degree, a primitive polarization, or the Hodge sum independently of both.

One such mechanism is now established in [the Galois evaluation follow-up](galois-covering-genus-bound.md): an actual Galois normalized evaluation, quasi-finite along complete general fibres of genus $2\leq g\leq G$, satisfies $e\leq4(g-1)$ and $d\leq1728(g-1)^3$, independently of evaluation degree. Outside that hypothesis, unramified-sheet intersections and exceptional evaluation remain uncontrolled; no absolute bound for arbitrary covering families follows.
