# A direct Hodge transition budget

Date: 2026-11-01. Status: new chain formulation of the inherited exact transition formulas, together with an explicit local-Hodge obstruction; pending independent mathematical review. The unrestricted Hodge bound remains unresolved.

The quantity $P(X)=h^{1,1}(X)+2h^{2,1}(X)$ gives a direct bound along certain actual transition paths without requiring bounded polarization volume or birational boundedness. All nonordinary small-contraction rank is paid by the produced middle-Hodge gain. The remaining positive charge is a specific excess of nodal circuit rank over relation rank. A bounded endpoint Hodge sum and a bound on this accumulated excess suffice. Neither a path with those bounds nor a uniform bound for the Picard-one endpoint is produced here.

## A chain theorem using only Hodge data

Write

$$
\rho(X)=h^{1,1}(X),\qquad h(X)=h^{2,1}(X),
\qquad s(X)=\rho(X)+h(X),\qquad P(X)=\rho(X)+2h(X).
$$

Consider an actual finite forward chain of smooth strict projective Calabi–Yau threefolds

$$
X=X_0\rightsquigarrow X_1\rightsquigarrow\cdots\rightsquigarrow X_m=B.
$$

Smooth deformations and projective flops may be inserted. Allow the following transition steps, always requiring the actual contraction and smoothing:

* A maximal partial small transition in the exact scope of the inherited [Picard transition budget](../../calabi-yau-threefold-hodge-bounds-2/work/picard-transition-budget.md): the source is smooth, the selected target is terminal Gorenstein with isolated singularities, and the produced intermediate partial resolution smooths all nonordinary singularities and all cyclic nodes while retaining the coloop nodes.
* A primitive type-II transition with a smooth del Pezzo exceptional surface, in the inherited [smooth-del-Pezzo transition scope](../../calabi-yau-threefold-hodge-bounds-2/work/primitive-endpoint-selection.md#a-controlled-divisorial-direction-is-available).
* A primitive type-III transition with a smooth ruled exceptional surface over a smooth curve of genus $g\ge2$, in the scope of [Grzelakowski, *Type III contractions and quintic threefolds*, arXiv:2010.13866v3, Proposition 0.1](https://arxiv.org/pdf/2010.13866v3#page=2).

For a small transition, retain the inherited integers

$$
a=\dim N_J,\quad
\delta=\sum_{p\in J}\frac{\mu_p-n_p}{2},\quad
q_J=\sum_{p\in J}n_p-a,
$$

and the cyclic nodal rank $r_C$ and node-relation rank $q_N$. The inherited exact formulas are

$$
\rho(X_i)-\rho(X_{i+1})=a_i+r_{C,i},
\qquad
h(X_{i+1})-h(X_i)=\delta_i+q_{J,i}+q_{N,i},
\qquad a_i\le2\delta_i.
\tag{1}
$$

Set

$$
\mathcal E=\sum_{\text{small steps }i}
\max\{0,r_{C,i}-2q_{N,i}\}.
\tag{2}
$$

**Theorem.** If $s(B)\le B_0$ for the endpoint of this actual path, then

$$
\boxed{s(X)\le2B_0-1+\mathcal E.}
\tag{3}
$$

There is no dependence on the length of the path, polarization volume, or the number of nonordinary singularities except through the exact terms already absorbed in (1). The endpoint hypothesis is only its Hodge-sum bound; no finite-type family, bounded degree, or birational boundedness of the endpoint class is assumed.

## Proof and signed credit

For a small transition, (1) gives the exact difference

$$
\begin{aligned}
P(X_i)-P(X_{i+1})
&=r_{C,i}-2q_{N,i}
-\bigl((2\delta_i-a_i)+2q_{J,i}\bigr)\\
&\le r_{C,i}-2q_{N,i}.
\end{aligned}
\tag{4}
$$

Both terms inside the parenthesis are nonnegative. The contribution of all nonordinary exceptional curves is therefore already paid for by middle-cohomology growth. The retained coloops contribute to neither the Picard drop nor the Hodge gain; they remain part of the subsequent source and eventually the endpoint.

For a smooth-del-Pezzo type-II step, the inherited formula is $\Delta\rho=-1$ and $\Delta h=t$ with $1\le t\le29$. Hence

$$
P(X_i)-P(X_{i+1})=1-2t\le-1.
\tag{5}
$$

For the stated smooth ruled type-III step,

$$
\Delta\rho=-1,\qquad\Delta h=2g-3,
$$

so

$$
P(X_i)-P(X_{i+1})=7-4g\le-1.
\tag{6}
$$

These steps require no positive charge. Summing (4)–(6), and using invariance under smooth deformation and flops, yields

$$
P(X)\le P(B)+\mathcal E.
$$

Since $\rho(B)\ge1$,

$$
P(B)=2s(B)-\rho(B)\le2B_0-1,
\qquad s(X)\le P(X),
$$

which proves (3).

The positive parts in (2) deliberately discard useful signed credit. The exact sum includes the negative terms in (4)–(6). Thus sufficiently large genus gains or nonordinary smoothing gains along the actual path can pay for a positive circuit excess at another step. Only an upper bound on this signed total is logically needed; a separate upper bound for each step is stronger than necessary.

## A bounded-circuit consequence

Suppose that at every small step the cyclic nodal configuration has a fundamental circuit basis whose supports have size at most a fixed $L$. The inherited combinatorial estimate gives

$$
r_C\le(L-1)q_N.
$$

For $c=\max\{2,L-1\}$, the same proof applied to $P_c=\rho+ch$ gives

$$
P_c(X_i)-P_c(X_{i+1})\le0
$$

for every permitted step. Consequently

$$
\boxed{s(X)\le cB_0-(c-1).}
\tag{7}
$$

In particular, fundamental circuits of size at most three give (3) with $\mathcal E=0$. No uniform circuit-size bound is asserted for actual Calabi–Yau contractions.

A single nodal circuit illustrates exactly what is unpaid. If it has $N$ nodes, then $r_C=N-1$ and $q_N=1$. A smoothable transition with that class configuration would have

$$
\Delta\rho=-(N-1),\qquad\Delta h=1,
\qquad P(X_i)-P(X_{i+1})=N-3.
\tag{8}
$$

No fixed positive coefficient of $h$ can pay for unrestricted circuit rank on the basis of these formulas alone. A proper subconfiguration of a circuit contains no relation, so the same fixed target does not supply a factorization into smaller smoothable nodal transitions. These are statements about the available transition criterion, not a construction of Calabi–Yau threefolds with arbitrarily large circuits.

## Why a smooth high-genus ruled divisor is paid

The smooth ruled sector permits a more precise comparison than a genus-only error term. For its primitive crepant contraction $f:X\to Y$, the inherited [full middle-Hodge inventory](../../calabi-yau-threefold-hodge-bounds-2/work/global-hodge-inventory.md) says

$$
h(X)=ih^{2,1}(Y)+g.
$$

Combining this with the actual smoothing formula gives

$$
\boxed{h(X_{i+1})-ih^{2,1}(Y)=3g-3.}
\tag{9}
$$

Thus the smoothing pays the entire geometric-irregularity contribution $g$, the lost Picard class, and an additional amount. In terms of the target Hodge sum,

$$
s(X_{i+1})-s(X)=2g-4\ge0.
$$

The smoothness, ruledness, primitivity, and genus assumptions are essential here. Formula (9) is the new comparison of two supplied results; the transition formula itself is published. Nonnormal exceptional surfaces and genus-one ruled contractions are not assigned this credit.

## The Picard-one endpoint does not move under smooth deformation

The chain theorem does not remove the rank-one problem. In any smooth connected family of strict projective Calabi–Yau threefolds, $b_2$ is constant and $h^{2,0}=0$. Hence

$$
\rho=h^{1,1}=b_2
$$

is constant, not merely generically minimal. If one fibre has Picard number one, every smooth fibre has Picard number one.

On such a fibre, every nonzero nef divisor class is a positive multiple of the ample ray. A nontrivial projective birational contraction would pull back an ample divisor on its positive-dimensional target to a nef nonample class, a contradiction. There is no small contraction and hence no first flop. The fibre has no different smooth projective minimal model reached by flops. Thus every rank-one fibre is birationally primitive.

This strengthens the direction of the research decision, rather than the classical no-contraction theorem: increasing the local deformation dimension does not produce an outgoing projective contraction anywhere inside the smooth rank-one deformation locus. The inherited [primitive endpoint production](../../calabi-yau-threefold-hodge-bounds-2/work/gross-primitive-endpoint-production.md) is compatible with choosing the constant family for this entire locus. Its existence theorem therefore does not bound the endpoint's $h^{2,1}$.

To use transitions on that remainder, one needs an actual singular degeneration enabling an inverse step or a different geometric structure. Local unobstructedness and the extension of a polarization over a small deformation do not produce such a boundary point.

## Local Hodge theory does not impose the missing rank bound

There is an explicit obstruction to extracting an absolute $h^{2,1}$ bound solely from integral local systems, Griffiths transversality, local Torelli, and a fixed rank-one algebraic degree-two system. For every integer $m\ge1$, those data admit a polarized weight-three variation of Calabi–Yau type with Hodge numbers

$$
(1,m,m,1).
\tag{10}
$$

This is a statement about variations of Hodge structure, not a family of Calabi–Yau threefolds. The elementary ball construction below makes the omitted geometric input precise. It is consistent with the Hermitian-domain framework of [Friedman–Laza, *Semi-algebraic horizontal subvarieties of Calabi–Yau type*, arXiv:1109.5632v4, §2.3 and §5](https://arxiv.org/pdf/1109.5632v4); no geometric realization for unbounded $m$ is inferred.

Take the constant unimodular symplectic lattice

$$
\Lambda=\bigoplus_{i=0}^m(\mathbf Ze_i\oplus\mathbf Zf_i),
\qquad Q(e_i,f_j)=\delta_{ij},\quad Q(e_i,e_j)=Q(f_i,f_j)=0.
$$

Inside $\Lambda_{\mathbf C}$ put

$$
w_0=e_0+if_0,\qquad w_j=e_j-if_j\ (j\ge1),
\qquad V=\operatorname{Span}_{\mathbf C}\{w_0,\ldots,w_m\}.
$$

Then $V$ is Lagrangian and $\Lambda_{\mathbf C}=V\oplus\overline V$. The Hermitian form

$$
\mathfrak h(a,b)=iQ(a,\overline b)
$$

on $V$ has signature $(1,m)$. Let $\mathbb B^m$ be its space of positive lines, written as

$$
L_z=\mathbf C\Omega(z),\qquad
\Omega(z)=w_0+\sum_{j=1}^m z_jw_j,
\qquad\sum_j|z_j|^2<1.
$$

Define the Hodge decomposition by

$$
H^{3,0}=L_z,\qquad H^{2,1}=L_z^{\perp_{\mathfrak h}}\subset V,
\qquad H^{1,2}=\overline{H^{2,1}},\qquad H^{0,3}=\overline{L_z}.
$$

The Hodge filtration is holomorphic:

$$
F^3=L_z,\qquad F^2=V,\qquad F^1=L_z^{\perp_Q},\qquad F^0=\Lambda_{\mathbf C}.
$$

It satisfies Griffiths transversality because the derivative of $L_z$ lies in the constant space $V$, and the derivative of $F^2$ vanishes. The symplectic form satisfies the Hodge orthogonality relations. With the weight-three convention $(-1)^3i^{p-q}Q(a,\overline a)>0$, polarization reduces to positivity of $\mathfrak h$ on $L_z$ and negativity on its orthogonal complement, which hold by construction.

The derivative of the period line is the usual isomorphism

$$
T_{\mathbb B^m,z}\simeq\operatorname{Hom}(L_z,V/L_z).
$$

Thus local Torelli has full rank $m$. The base is smooth, the local system is integral and trivial, and the Hodge line has the explicit nowhere-zero local section $\Omega(z)$. One may independently add a constant rank-one weight-two lattice of type $(1,1)$; it does not restrict $m$.

Accordingly, $h^{2,0}=0$ explains why degree-two classes remain algebraic and why a chosen polarization extends locally. It does not place an absolute bound on the rank $2+2h^{2,1}$ of degree-three cohomology. A proof through Hodge theory needs an additional restriction arising from actual projective threefold geometry, such as a controlled singular boundary or an independent constraint on which of these variations can occur geometrically.

## Remaining direct target

The chain theorem separates two genuinely Hodge-level tasks: bound the endpoint Hodge sum, and bound the signed transition charge. Both are weaker requirements than placing all endpoints in a bounded algebraic family. The current production results provide neither requirement for every source.

For the rank-one remainder, the missing statement is an absolute bound on the dimension of its actual local deformation space, equivalently on $h^{2,1}$, or a controlled inverse transition to a class already having such a bound. Smooth deformation, semiampleness of existing nef divisors, and the abstract local-system constraints above leave that missing statement intact. This is the precise obstacle identified by this direct route; it is not evidence against the original proposition.
