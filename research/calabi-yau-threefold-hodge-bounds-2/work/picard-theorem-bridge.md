# A bounded Cartier-rank endpoint and its divisor-class defect

Date: 2026-10-28. Starting state: `610b294`. Status: a new application of the published Heath–Brown–Wilson contraction theorem to the selected small ample model, followed by exact divisor-class accounting. The application and accounting await separate mathematical review. The endpoint theorem itself is an existing primary result. No absolute bound for the source Picard number or Hodge sum is proved, and no additional October rank theorem is used.

## Result

Let

$$
f:X\longrightarrow Y
\tag{1}
$$

be a projective small crepant resolution, with $X$ a smooth strict projective Calabi–Yau threefold and $Y$ having isolated terminal Gorenstein singularities. Let $A$ be ample Cartier on $Y$, and suppose

$$
c=c_2(X)f^*A>0.
\tag{2}
$$

**Proposition.** There exists a projective birational contraction

$$
g:Y\longrightarrow Z
\tag{3}
$$

to a canonical Gorenstein Calabi–Yau model such that

$$
\boxed{\rho(Z)\le13.}
\tag{4}
$$

Here $\rho$ denotes the Cartier Picard number. The composite $F=g\circ f:X\to Z$ is a crepant resolution. If $t(F)$ is the number of prime divisors contracted by $F$, and

$$
\operatorname{def}_{\rm Cl}(Z)
=\dim_{\mathbf Q}\bigl((\operatorname{Cl}(Z)/\operatorname{Pic}(Z))\otimes\mathbf Q\bigr),
\tag{5}
$$

then the source Picard number is exactly

$$
\boxed{
h^{1,1}(X)=\rho(X)
=\rho(Z)+t(F)+\operatorname{def}_{\rm Cl}(Z).
}
\tag{6}
$$

Consequently,

$$
\boxed{h^{1,1}(X)\le13+t(F)+\operatorname{def}_{\rm Cl}(Z).}
\tag{7}
$$

This produces an actual endpoint beyond $Y$, without any hypothesis that its cone is polyhedral or that small contractions are absent. The unbounded terms in (7) are the exceptional-prime count and the global failure of Weil divisors to be Cartier.

## Primary contraction theorem

[Heath–Brown–Wilson, *Calabi–Yau threefolds with $\rho>13$*, Mathematische Annalen 294 (1992), 49–57, Theorem and Remark (2) on p. 49](https://gdz.sub.uni-goettingen.de/fulltext/PPN235181684_0294/00000055?_format=xml), gives a birational contraction decreasing Picard number when it exceeds thirteen. Remark (2) extends the assertion to Calabi–Yau models with nonzero second Chern functional and explains that the contractions can be chosen to preserve its nonvanishing, so they iterate to an endpoint of Picard number at most thirteen. The exceptional locus of each step is covered by rational curves. The published identifier is [DOI 10.1007/BF01934312](https://doi.org/10.1007/BF01934312).

The model class is the one defined by [Wilson, *Calabi–Yau manifolds with large Picard number*, Inventiones Mathematicae 98 (1989), p. 140](https://gdz.sub.uni-goettingen.de/fulltext/PPN356556735_0098/00000146?_format=xml): normal projective threefolds with rational Gorenstein singularities admitting a smooth Calabi–Yau crepant resolution. The earlier threshold was nineteen. In particular, this class includes the present non-$\mathbf Q$-factorial $Y$.

For clarity, the second Chern functional on a model $W$ with crepant resolution $p:X\to W$ is

$$
c_2^{\rm res}(W)(D)=c_2(X)p^*D
\qquad(D\text{ Cartier}).
\tag{8}
$$

It is intrinsic: rational singularities and Riemann–Roch on $X$ give

$$
\chi(W,\mathcal O_W(D))
=\frac{D^3}{6}+\frac{c_2^{\rm res}(W)(D)}{12}.
\tag{9}
$$

No replacement of this functional by an unrelated singular Chern-class convention is needed. Equation (2) makes it nonzero on $Y$. If $\rho(Y)>13$, apply the cited model assertion, and repeat while Picard number exceeds thirteen. The preservation statement in Remark (2) keeps the functional nonzero at every stage. Picard number strictly decreases, so the process terminates. If $\rho(Y)\le13$, take $g$ to be the identity. This proves (3)–(4).

The theorem preserves nonvanishing of (8), not its value on the initially selected ample class. It gives no bound for the number of contraction steps beyond the tautological decrease in Picard number.

## Exact divisor-class accounting

Let $E_1,\ldots,E_t$ be the prime exceptional divisors of $F:X\to Z$. Pushforward of Weil divisors gives the exact sequence

$$
0\longrightarrow\bigoplus_{i=1}^t\mathbf Z[E_i]
\longrightarrow\operatorname{Cl}(X)
\longrightarrow\operatorname{Cl}(Z)
\longrightarrow0.
\tag{10}
$$

Here is a direct proof. Every prime divisor of $Z$ has a strict transform on $X$, proving surjectivity. If a divisor class maps to zero, subtract the principal divisor of the same rational function on both birational models; what remains on $X$ is supported on the exceptional primes. Finally, if a linear combination of the $E_i$ is principal, its defining rational function has zero divisor on normal projective $Z$, hence is constant. Thus the exceptional classes in (10) are independent.

Since $X$ is smooth, $\operatorname{Cl}(X)=\operatorname{Pic}(X)$. Its $\operatorname{Pic}^0$ vanishes, so its rank is $\rho(X)$. Therefore $\operatorname{Cl}(Z)$ is finitely generated and

$$
\operatorname{rank}\operatorname{Cl}(Z)=\rho(X)-t.
\tag{11}
$$

The rational singularities of $Z$ give $H^1(Z,\mathcal O_Z)=0$, so $\operatorname{Pic}(Z)$ also has rank $\rho(Z)$. Taking ranks in (10) and then in $\operatorname{Pic}(Z)\subset\operatorname{Cl}(Z)$ proves (6).

Applying the same argument to the original small map $f$ gives

$$
\operatorname{def}_{\rm Cl}(Y)=\rho(X)-\rho(Y).
\tag{12}
$$

Subtracting the two identities yields the exact bookkeeping formula

$$
\boxed{
\rho(Y)-\rho(Z)
=t(F)+\operatorname{def}_{\rm Cl}(Z)-\operatorname{def}_{\rm Cl}(Y).
}
\tag{13}
$$

In particular, if $g$ is small, then $F$ is small and $t(F)=0$. Lowering the Cartier Picard number increases the class-group defect by exactly the same amount:

$$
\boxed{
\operatorname{def}_{\rm Cl}(Z)
=\operatorname{def}_{\rm Cl}(Y)+\rho(Y)-\rho(Z).
}
\tag{14}
$$

Moreover $H^2(X,\mathbf Q)\simeq IH^2(Z,\mathbf Q)$ in this case. Thus a Cartier rank at most thirteen does not bound the second intersection Betti number. The lost Cartier classes survive as non-Cartier Weil classes. For a $\mathbf Q$-factorial endpoint, by contrast, $\operatorname{def}_{\rm Cl}(Z)=0$, but (6) still retains the exceptional-prime count.

## The selected polarization

If $g$ is nontrivial, the original ample class $A$ cannot be the numerical pullback of a Cartier or $\mathbf R$-Cartier class on $Z$. Indeed a nontrivial projective birational contraction has a contracted curve $C$, and

$$
A\cdot C>0,
\qquad(g^*B)\cdot C=0.
\tag{15}
$$

In particular, the original minimum volume $A^3$ and pairing (2) cannot be inserted unchanged into an ample-polarization estimate on $Z$.

When $g$ is small, the class $g_*A$ is a Weil divisor on $Z$. It cannot be $\mathbf Q$-Cartier: otherwise its pullback agrees with $A$ in codimension one, hence as a divisor class on $Y$, contradicting (15). The complete section spaces still agree in the common function field, but the section ring of this Weil divisor recovers the original ample model $Y$. The contraction has not supplied a new Cartier polarization of controlled cube or Chern pairing on $Z$.

When $g$ has divisorial exceptional locus, the composite resolution need not remain small and the exact source-to-intersection-Hodge identification from [the selected small model](nef-model-hodge-transfer.md) cannot simply be carried over. Equation (6) records the entire degree-two loss without assuming such an identification.

## A divisorial support can increase the minimum volume

The following elementary calculation, supplied by the nef-arithmetic route in this batch, makes one polarization loss explicit. It is a general contraction calculation, not a constructed unbounded family.

Suppose $W$ is a smooth strict Calabi–Yau threefold, $L$ is ample and integral, and a primitive contraction sends a smooth del Pezzo divisor $E$ to a point. Write

$$
L|_E\equiv-aK_E,\qquad a>0,\qquad
d=K_E^2=E^3\in\{1,\ldots,9\}.
$$

Assume also the minimum-selector atomicity inequality $h^0(W,L-E)\le1$, and put $V=L^3$, $c=c_2(W)L$. Adjunction gives $E|_E=K_E$, so the support

$$
D=L+aE
$$

is numerically trivial on $E$. It is positive on every curve not contained in $E$, because $L$ is ample and such a curve has nonnegative intersection with $E$. Thus $D$ is nef. The intersection calculation is

$$
\boxed{D^3=V+da^3>V,\qquad
c_2(W)D=c+a(12-2d).}
\tag{16}
$$

For the second identity, $c_2(W)E=c_2(E)-K_E^2=12-2d$. Surface vanishing and Riemann–Roch give

$$
h^0(E,L|_E)=1+\frac d2a(a+1).
$$

Restriction of sections and atomicity therefore imply only

$$
\boxed{2V+c\le24+6da(a+1).}
\tag{17}
$$

For $d\ge7$, nonnegativity of $c_2(W)D$ bounds $a\le c/(2d-12)$; substitution into (17) gives an estimate of order $V=O(c^2)$. This remains compatible with $c/V\to0$. For $d\le6$, that Chern nonnegativity supplies no upper bound for $a$. In all cases, the actual nef support in (16) has larger cube, so minimum-volume selection alone does not exclude this divisorial operation.

## Relation to the diagram bound

[Nikulin–Shokurov, arXiv:alg-geom/9401010v2, September 12, 1994, §5](https://arxiv.org/pdf/alg-geom/9401010v2), proves its rank-$163$ result for the special “very good” $\mathbf Q$-factorial models of Definition 5.4, with a finite polyhedral cone, no small extremal ray, and no nonzero rational nef cube-zero class. The definition uses a divisorial face contraction and a lifting condition on downstream divisorial rays. Its general model extension is Conjecture 5.3. Those hypotheses do not apply to a nontrivial small ample-model contraction. The present endpoint (4) comes instead from Heath–Brown–Wilson and does not change the scope of the diagram theorem.

## Remaining requirement

The classical theorem reduces Cartier rank on an actual further model. To turn (7) into an absolute bound one must control

$$
t(F)+\operatorname{def}_{\rm Cl}(Z).
\tag{18}
$$

No absolute estimate for (18) is obtained here from the endpoint theorem, the original selector's atomicity, or the current singular-jet estimate. A purely small sequence preserves the source intersection cohomology while increasing the defect as in (14); a divisorial sequence introduces the exceptional-prime term. The separate [conditional middle-Hodge bound](conditional-top-form-hodge-bound.md) also does not bound either term in (18).
