# Field replacement in optimized normal-closure selection

Date: 2026-10-28. Status: new field-replacement theorem and ramification-cancellation criterion, with proofs below, pending separate mathematical review. No uniform upper bound for the optimized volume is proved. The fixed-source degree-four family in [normal-closure-volume.md](normal-closure-volume.md) is not used as an obstruction to a minimum-degree selection: that source also has a degree-two rational quotient.

## Result

Let $F=\mathbf C(X)$ for a smooth projective strict Calabi–Yau threefold. A rationally connected subfield means a subfield of transcendence degree three admitting a smooth projective rationally connected model. For a finite subfield $K\subset F$, write $L_K$ for its normal closure and put

$$
v(F/K)=\frac{\operatorname{vol}(L_K)}{[L_K:F]},
\tag{1}
$$

where the canonical volume is zero when the closure is not of general type.

The lexicographic minimum of

$$
\bigl([F:K],v(F/K)\bigr)
\tag{2}
$$

over rationally connected subfields exists. Existence does not supply an upper bound.

For every non-Galois cubic map to a rationally connected target, the canonical field normal form in [cubic-field-reduction.md](cubic-field-reduction.md) gives

$$
c=\mathbf C(j),\qquad E=\mathbf C(u),\qquad
[E:c]=3,\qquad F=KE.
\tag{3}
$$

It gives a concrete way to change the target field:

**Field-replacement theorem.** Suppose $a,b\in K$ are algebraically independent over $c$ and

$$
A=c(a,b)\subset K,\qquad [K:A]=q<\infty.
\tag{4}
$$

Then

$$
\boxed{K'=E(a,b)=\mathbf C(u,a,b)\subset F
\text{ is rational},\qquad [F:K']=q.}
\tag{5}
$$

Consequently:

* If $q<3$, the replacement strictly lowers the covering degree. In fact $q=1$ is impossible because it would make $F$ rational, while $q=2$ puts $X$ in the already bounded quadratic-quotient class.
* If $q=3$ and $K/A$ is cyclic, $F/K'$ is cyclic. Its normal closure is $F$, so its normalized canonical volume is zero. This strictly improves any positive secondary minimum while preserving degree.
* If $q=3$ and $K/A$ is non-Galois, the two $S_3$ normal closures over $A$ must have distinct quadratic resolvents. Their common closure has group $S_3\times S_3$.
* The resulting biquadratic extension of $F$ has a third quadratic subextension $M/F$ with $p_g(M)\ge2$. Its reduced branch divisor on smooth $X$ is the symmetric difference $B_1\mathbin\triangle B_2$ of the two cubic-closure branch divisors. If that difference is nonbig, $X$ has a fibred smooth Calabi–Yau flop model. A uniform volume bound for that difference also gives a uniform Hodge bound.

Thus the same-degree replacement has a useful geometric consequence even when its two closure volumes cannot be ordered: it produces a third Galois cover on which common divisorial ramification cancels. The remaining requirement is to produce the relative projection or control the volume of the parity residual. Neither is automatic from degree minimality.

## Input and optimization domain

The input scope and source class are those of [ENTRY.md](../ENTRY.md) and [input/README.md](../input/README.md), reread for this continuation from commit `d8741b3`. No accepted 2026 paper is audited. The cubic canonical normal form is used as an established deduction of this unit; its field identities, not a choice of target model, are the input to (3).

Every projective threefold admits a generically finite rational map to projective three-space, so the domain of (2) is nonempty. Degrees are positive integers and hence have a minimum. They are at least two for the present $X$.

For any finite Galois extension $L/F$, choose a smooth projective equivariant model $Y$ and let $H=\operatorname{Gal}(L/F)$. Its global quotient pair satisfies

$$
K_Y=q^*(K_Q+\Delta_H),\qquad
\operatorname{vol}(Q,K_Q+\Delta_H)
=\frac{\operatorname{vol}(L)}{|H|}.
\tag{6}
$$

[Hacon–McKernan–Xu, *On the birational automorphisms of varieties of general type*, arXiv:1011.1464v2, Theorem 1.4](https://arxiv.org/pdf/1011.1464) proves the descending chain condition for the volumes of global quotient pairs in fixed dimension. Adjoining the value zero preserves this condition. A nonempty set with the descending chain condition has a least element. Apply this to (6), restricted to maps of minimum degree, to obtain the secondary minimum in (2).

The argument does not require bounding the closure group before establishing attainment. It supplies no rate, effective search procedure, or uniform upper bound for the attained value.

Theorem B of [normal-closure-volume.md](normal-closure-volume.md#bounded-normalized-volume-does-bound-the-intermediate-source) explains why a uniform upper bound for the positive minimum would be useful. The task here is to change the field inclusion in a controlled way, rather than to restate that sufficient condition.

## General form of the field replacement

The degree calculation is not specific to three.

**Lemma.** Let $E_0\subset E_1$ be a finite extension of fields containing $\mathbf C$, with $\operatorname{trdeg}_{\mathbf C}E_0=d$. Suppose $E_0\subset K\subset F$,

$$
F=KE_1,\qquad
[F:K]=[E_1:E_0]=e.
\tag{7}
$$

Choose elements $a_1,\ldots,a_{3-d}\in K$ algebraically independent over $E_0$, and put

$$
A=E_0(a_1,\ldots,a_{3-d}),\qquad
q=[K:A]<\infty.
$$

Then

$$
K'=E_1(a_1,\ldots,a_{3-d})\subset F,
\qquad [F:K']=q.
\tag{8}
$$

If $E_1$ has a rationally connected smooth projective model, so does $K'$. If $K/A$ is Galois, then $F/K'$ is Galois of the same degree and group.

**Proof.** The degree equality in (7) says that the minimal polynomial of a primitive generator of $E_1/E_0$ remains irreducible over $K$. It remains irreducible over the smaller field $A$ as well, so $[K':A]=e$. Tower degrees give

$$
[F:A]=[F:K][K:A]=eq
=[F:K'][K':A]=e[F:K'],
$$

proving (8). Algebraic extension of the coefficient field preserves algebraic independence of the $a_i$, so $K'$ is purely transcendental of degree $3-d$ over $E_1$. A product of a rationally connected model of $E_1$ with projective space is rationally connected. Finally $F=KK'$ is the scalar extension of $K/A$ to $K'$; the degree calculation shows that this scalar extension does not lower its degree. Galoisness and its group are preserved. $\square$

For (3), $E_0=c$ and $E_1=E$ are rational curve fields, so $K'$ in (5) is a rational threefold field. Geometrically, the generic surface of the target pencil $j$ has function field $K/c$. A degree-$q$ rational map of that surface to $\mathbf P^2_c$ supplies $a,b$. After the base change $u\mapsto j$, the same two functions give a rational map

$$
X\dashrightarrow\mathbf P^1_u\times\mathbf P^2_{a,b}
$$

of degree $q$. Thus the replacement changes the embedded transcendence-degree-three subfield of $F$. It is not a resolution, flop, or birational change of model of $K$.

The lemma also applies when a higher-dimensional canonical-orbit argument supplies (7). In that setting rational connectedness of the $E_1$-model is a hypothesis to verify; no unproved general orbit-field decomposition is being inserted here.

## Consequence for a cubic minimum

Suppose a cubic $K\subset F$ attains (2) and its secondary value is positive. Define the relative irrationality of the generic $j$-surface to be

$$
\operatorname{irr}_c(K)
=\min\{[K:c(a,b)]:a,b\text{ algebraically independent over }c\}.
\tag{9}
$$

The field-replacement theorem gives

$$
\operatorname{irr}_c(K)\ge3.
\tag{10}
$$

Moreover, no relative projection realizing degree three can be Galois. Otherwise the replacement has the same degree and secondary value zero. These are restrictions on the generic target surface and its maps over the actual field $c=\mathbf C(j)$, not merely over an algebraic closure of $c$.

More generally, a relative Galois projection of uniformly bounded degree supplies an actual bounded-degree Galois map from $X$ to a rational target through (8). The source is then covered by the existing Galois-quotient boundedness mechanism, even if that degree is greater than three. Producing such relative projections uniformly is not proved here.

In the general-type cubic branch, the generic $j$-surface is itself of general type: its finite base change is birational to the generic canonical-pencil surface on the closure. Therefore (10) does not reduce the situation to geometrically rational surfaces. A bound for relative projection degree, or a mechanism producing a Galois projection, remains necessary.

## The Calabi–Yau condition excludes a shared resolvent

Assume now $q=3$ in (4), with $K/A$ non-Galois. Let

$$
\widehat E=\mathbf C(t),\qquad
C=A\widehat E,
\qquad E'=AE=K',
$$

where $\widehat E/c$ is the fixed $S_3$ closure in the cubic canonical normal form. Let $N/A$ be the normal closure of $K/A$. Thus

$$
\operatorname{Gal}(C/A)=\operatorname{Gal}(N/A)=S_3,
\qquad [E':A]=[K:A]=3.
\tag{11}
$$

The original and replaced normal closures are respectively

$$
L=KC,\qquad L'=NE'.
\tag{12}
$$

The canonical normal form ensures $[KC:K]=6$. Therefore $[L:A]=18$ and $[F:A]=9$. Also $E'$ is not contained in $N$: otherwise its $S_3$ normal closure $C$ would equal $N$, contradicting $[F:A]=9$. Hence $[L':A]=18$. The extension $L'/E'$ is $S_3$-Galois, and the subgroup fixing its cubic intermediate field $F$ has order two and trivial core; this verifies the second equality in (12) as the actual normal closure.

The intersection $N\cap C$ is Galois over $A$. The normal quotient structure of $S_3$ leaves only degrees one, two, or six. Degree six would give $N=C$ and is excluded above. The remaining degree-two possibility is excluded by the source's canonical representation.

Suppose for contradiction that the two quadratic resolvents coincide. Then $P=NC$ has degree eighteen over $A$, so (12) gives $L=L'=P$. Its group is

$$
\Gamma=\operatorname{Gal}(P/A)
\simeq(\mathbf Z/3)^2\rtimes\mathbf Z/2,
\tag{13}
$$

with the involution acting by simultaneous inversion. The subgroup $H=\operatorname{Gal}(P/F)$ is an order-two reflection.

Choose a smooth projective $\Gamma$-model $W$ of $P$ resolving the source maps, and let $\Omega$ be the pullback of the volume form on $X$. Invariant canonical forms descend to regular canonical forms on smooth models of the invariant field, as used in [the cubic canonical representation](cubic-field-reduction.md#the-canonical-representation). Thus

$$
\dim H^0(W,K_W)^H=1,
\qquad H^0(W,K_W)^\Gamma=0.
\tag{14}
$$

The irreducible representations of (13) are the trivial character, the sign character, and four two-dimensional representations induced from the nonzero characters of $(\mathbf Z/3)^2$ in inverse pairs. Their $H$-fixed dimensions are respectively one, zero, and one. Therefore $\Omega$ belongs to a unique two-dimensional irreducible constituent $V$.

In each such constituent, the projective and linear kernels coincide and have order three. Indeed a translation acts as $\operatorname{diag}(\zeta,\zeta^{-1})$, which is scalar only when $\zeta=1$, while a reflection is not scalar. The original canonical ratio $t$ is the ratio of two independent forms in $V$. It is nonconstant and its $A$-field is $C=A(t)$. Hence this common kernel is $\operatorname{Gal}(P/C)$.

The subgroup fixing $K'=E'=A(u)$ is generated by $H$ and $\operatorname{Gal}(P/C)$: modulo the latter kernel it is the order-two stabilizer of $u=t^2$ in $S_3$. Both generators fix $\Omega$, so $\Omega$ descends to a nonzero regular canonical form on a smooth model of $K'$. This contradicts rationality of $K'$.

We have proved

$$
\boxed{N\cap C=A,\qquad
\operatorname{Gal}(P/A)=S_3\times S_3,
\qquad P=NC.}
\tag{15}
$$

Thus an apparent field-theoretic volume tie cannot occur in this Calabi–Yau replacement. The strict source Hodge condition supplies more than the abstract cubic field lattice.

## The third quadratic cover

Put

$$
G_1=\operatorname{Gal}(N/A),\quad
G_2=\operatorname{Gal}(C/A),\quad
H_1=\operatorname{Gal}(N/K),\quad
H_2=\operatorname{Gal}(C/K').
$$

Here $G_i\simeq S_3$ and $H_i\simeq\mathbf Z/2$. In the product group of (15), the relevant fixed fields are

$$
\begin{aligned}
F&=P^{H_1\times H_2},&
K&=P^{H_1\times G_2},&
K'&=P^{G_1\times H_2},\\
L&=P^{H_1\times1},&
L'&=P^{1\times H_2}.&&
\end{aligned}
\tag{16}
$$

Thus $P/F$ is biquadratic. Let $H_\Delta\subset H_1\times H_2$ be the diagonal subgroup and define

$$
M=P^{H_\Delta},\qquad [M:F]=2.
\tag{17}
$$

The source volume form's full canonical orbit on a smooth model of $P$ is necessarily $\operatorname{Std}\otimes\operatorname{Std}$. To see this, the irreducible product representations with a nonzero $(H_1\times H_2)$-fixed space are

$$
1\otimes1,\quad
\operatorname{Std}\otimes1,\quad
1\otimes\operatorname{Std},\quad
\operatorname{Std}\otimes\operatorname{Std}.
$$

Each has a one-dimensional fixed space. The trivial constituent is absent because $A$ is rational. The next two would make the source form invariant under the group fixing $K$ or $K'$, contrary to their rational connectedness. Since the fixed space for $F$ has dimension one, exactly one copy of the last constituent contains $\Omega$.

Each $H_i$ has eigenvalues $+1,-1$ on its standard representation. The diagonal involution consequently fixes the two tensor directions with signs $(+,+)$ and $(-,-)$. Both give regular canonical forms on a smooth model of $M$. Therefore

$$
\boxed{p_g(M)\ge2,\qquad\kappa(M)\ge1.}
\tag{18}
$$

The positive Kodaira dimension is essential: an arbitrary auxiliary cover of Kodaira dimension zero would not give the same boundedness alternative without further hypotheses on a lower quotient.

There is also a useful expression by canonical ratios. Adapt the two standard bases so that the $H_i$-fixed vectors have sign $+$, and let their sign-$-$ ratios be $t_1,t_2$, with $t_2=t$ up to a fractional linear coordinate change respecting $H_2$. The known field identity $t\in C=P^{G_1}$ shows that the column ratio of the four orbit forms is independent of the $G_1$ translate. Thus these forms satisfy the Segre relation, and they can be written as

$$
\Omega,\qquad t_1\Omega,\qquad
t_2\Omega,\qquad t_1t_2\Omega.
$$

In particular $M=F(t_1t_2)$ and the first and last forms descend to $M$. The representation argument proving (18) does not require the canonical orbit image to dominate this Segre surface; it can have smaller dimension.

## Cancellation of the divisorial branch

Write the two quadratic extensions over $F$ as

$$
L=F(\sqrt{d_1}),\qquad
L'=F(\sqrt{d_2}).
$$

The third cover is exactly

$$
M=F(\sqrt{d_1d_2}).
\tag{19}
$$

For every primitive divisorial valuation $v$ of $F$, ramification is the parity of $v(d_i)$. Consequently its three branch indicators satisfy

$$
\epsilon_M(v)=\epsilon_L(v)+\epsilon_{L'}(v)\pmod2.
\tag{20}
$$

Let $B_1,B_2$ be the reduced branch divisors on the original smooth $X$, and put

$$
B_\Delta=B_1+B_2-2(B_1\wedge B_2),
\tag{21}
$$

where the minimum is coefficientwise. This is the reduced symmetric difference of their supports, and it is the branch divisor of $M/F$ on $X$.

Let $q:Z\to X$ be the finite normalization in $M$. The quadratic cover has branch boundary $\tfrac12B_\Delta$, so

$$
K_Z\sim_{\mathbf Q}q^*\!\left(\frac12B_\Delta\right).
\tag{22}
$$

No canonical-singularity claim for $Z$ is needed. For a smooth resolution $\widetilde Z\to Z$, a regular pluricanonical form on $\widetilde Z$ is regular at every prime of the normal $Z$. Thus its section space injects into the reflexive pluricanonical section space on $Z$. Finite pullback preserves Iitaka dimension and multiplies volume by degree. It follows that

$$
\boxed{
1\le\kappa(M)\le\kappa(X,B_\Delta),\qquad
\frac{\operatorname{vol}(M)}2
\le\frac18\operatorname{vol}_X(B_\Delta).
}
\tag{23}
$$

The lower inequality uses (18). The volume upper bound retains any noncanonical resolution correction in the correct direction.

**Parity-residual criterion.** In the cubic replacement above:

* If $B_\Delta$ is nonbig, (23) forces $\kappa(M)\in\{1,2\}$. The structural core of [non-general-type-normal-closure.md](non-general-type-normal-closure.md#positive-nonmaximal-kodaira-dimension), applied to the Galois extension $M/F$, gives a fibred smooth Calabi–Yau flop model of $X$.
* For a collection with $\operatorname{vol}_X(B_\Delta)\le V$ uniformly, the sources are uniformly Hodge bounded. The cases $\kappa(M)=1,2$ use the fibred theorem. The case $\kappa(M)=3$ uses (23) and the normalized-volume criterion in [normal-closure-volume.md](normal-closure-volume.md#bounded-normalized-volume-does-bound-the-intermediate-source).

This is an actual replacement of the auxiliary field extension. It cancels common ramification at every divisorial valuation by (20), even though the two original branch divisors or closure volumes may be large. The criterion requires control of the residual support or its volume; a large count of common components alone is not such control.

For a precise sufficient condition for strict auxiliary-volume improvement, suppose the finite normalization for $L/F$ is canonical. Then

$$
\frac{\operatorname{vol}(L)}2
=\frac18\operatorname{vol}_X(B_1).
$$

Thus $\operatorname{vol}_X(B_\Delta)<\operatorname{vol}_X(B_1)$ implies $\operatorname{vol}(M)/2<\operatorname{vol}(L)/2$. Without canonicality, the latter equality must not be used. A quantitative discrepancy bound can replace it, as in [orbifold-tensor-descent.md](orbifold-tensor-descent.md).

The cover $M/F$ need not be the normal closure of a degree-three rationally connected quotient. Accordingly a strict decrease to $M$ is an auxiliary-cover improvement, not automatically a contradiction to the minimum in (2). The Hodge criterion nevertheless applies because (18) excludes Kodaira dimension zero and the positive-volume theorem needs no lower rationally connected field.

## An actual movable divisor on the source

The third cover produces more than a support comparison. Put

$$
r=t_1t_2\in M,\qquad f=r^2\in F,\qquad D=(f)_\infty
\tag{24}
$$

on the original smooth $X$. Then

$$
\boxed{0<D\le B_\Delta,\qquad
D\text{ is integral, reduced, and movable},\qquad
\kappa(X,D)\ge1.}
\tag{25}
$$

To prove the pole assertion, let $v$ be a prime valuation on $X$ and extend it to $w$ on $M$, with ramification index $s\in\{1,2\}$. Since $\Omega_X$ has no zero, its pullback has order $s-1$ at $w$. The other descended canonical form $r\Omega$ is regular, so

$$
\frac{s}{2}\operatorname{ord}_v(f)+(s-1)\ge0.
\tag{26}
$$

For $s=1$ this permits no pole; for $s=2$ it permits at most a simple pole. This proves the reduced inclusion in (25). The ratio $r$ is nonconstant because its canonical form is independent of $\Omega$; hence $f$ is nonconstant and its pole divisor on projective $X$ is nonzero. The sections $1,f$ of $\mathcal O_X(D)$ have disjoint zero-divisor supports, so their pencil has no fixed prime. Thus $D$ is movable and its complete section ring has Iitaka dimension at least one.

The cancellation is visible at this source-divisor level. The individual pole divisors $(t_i^2)_\infty$ are also reduced and movable. They have no common prime component: a simultaneous simple pole would violate regularity of $t_1t_2\Omega$. At a prime branched in both original double covers, the third cover is unramified, so (26) forces every potential product pole to cancel. Formula (25) retains only the actual residual poles.

Apply the existing movable-divisor MMP from [volume-reduction.md](volume-reduction.md#the-positive-iitaka-dimension-alternative). If $\kappa(X,D)=1$ or $2$, its nef endpoint on a smooth Calabi–Yau flop model is semiample and gives a fibration. If $\kappa(X,D)=3$, then $D$ is an actual integral big movable divisor and

$$
\operatorname{vol}_X(D)\le\operatorname{vol}_X(B_\Delta).
\tag{27}
$$

Therefore a uniform parity-residual volume bound supplies the old [movable-volume boundedness hypothesis](../../calabi-yau-threefold-hodge-bounds/work/movable-volume-saturation.md) directly on the source. Even when $B_\Delta$ is big, nonbigness of this particular $D$ already proves the fibration alternative. The dimension of the displayed pencil alone is not being confused with the Iitaka dimension of its complete divisor class.

## The two cubic targets in the replacement frame

Within the fixed frame $A\subset F$ of (15)–(16), $K$ and $K'$ are the only fields $A\subset A'\subset F$ with $[F:A']=3$.

Such a field corresponds to an order-twelve subgroup $J\subset S_3\times S_3$ containing $H_1\times H_2$. Each projection of $J$ contains $H_i$, so is either $H_i$ or $S_3$. If one projection is $H_i$, the order forces $J$ to be $H_1\times S_3$ or $S_3\times H_2$. If both projections are surjective, the subdirect-product classification gives possible orders six, eighteen, or thirty-six, according to the common quotient $S_3$, $\mathbf Z/2$, or $1$. Order twelve is absent.

Thus group theory cannot turn the third quadratic cover in (17) into a third cubic target containing the same $A$. Further degree-three selection must compare $L$ and $L'$, or change the relative parametrization $A$. For reference, their common overfield only gives

$$
\operatorname{vol}(P)\ge2\operatorname{vol}(L),\qquad
\operatorname{vol}(P)\ge2\operatorname{vol}(L'),
$$

which supplies no ordering between the two original candidates.

## What inherited quotient operations can change

There is a separate elementary restriction on attempts to reduce a selected closure using only its given monodromy action. Write $L/K$ for a normal closure, $G=\operatorname{Gal}(L/K)$, and $H=\operatorname{Gal}(L/F)$. Then $H$ is core-free in $G$.

Suppose $H\subset J\subset G$ and $N\subset H$ is normalized by $J$. Quotienting the cover by $N$ and retaining the inherited action of $J/N$ gives fields

$$
K_J=L^J\subset F\subset L^N,
\qquad [F:K_J]=[J:H].
\tag{28}
$$

If this construction preserves the original degree $[G:H]$, then $J=G$. Normality then gives $N\subset\operatorname{core}_G(H)=1$, so the quotient has not changed $L$ at all. Every nontrivial reduction of the closure through this inherited group action therefore lowers degree first. It is an admissible selection improvement only when $K_J$ is rationally connected.

By contrast, the field replacement (5) is not generally comparable with $K$ by inclusion and can preserve degree while changing the normal closure. This is why it can address the secondary objective whereas target MMP steps cannot. Every target birational modification preserving $K\subset F$ preserves both entries of (2), independently of what happens to an extraction divisor on a model.

For a minimum-degree map, proper intermediate rationally connected fields are excluded. The remaining nonuniruled intermediate fields cannot simply be declared harmless: a dominant rational map between varieties of Kodaira dimension zero can have exceptional sheets, and the normal closure need not be inferred to have Kodaira dimension zero. No such tower argument is used in the theorem above.

## Remaining production requirement

The optimized selection problem has acquired an actual field operation and a precise test of its effect:

* A low-degree relative projection replaces the target and lowers the covering degree.
* A same-degree relative Galois projection replaces the target and lowers a positive closure volume to zero.
* The Calabi–Yau canonical representation excludes a shared quadratic resolvent in the remaining cubic replacement.
* The distinct-resolvent case produces a third quadratic cover and an actual reduced movable source divisor supported on the symmetric difference of the original branch divisors. Nonbig support, or nonbigness of that movable divisor itself, gives a smooth Calabi–Yau fibration; a uniform volume bound gives Hodge boundedness.
* Exactly two cubic targets lie in the fixed replacement frame. Comparing their original closure volumes still requires geometry beyond the group calculation.

The next necessary input is geometric: a uniform relative projection theorem for the generic target surface, or control of the movable pole divisor after parity cancellation. Degree minimality and the descending chain condition do not supply either input. No unbounded sequence of optimized minima, and no uniform bound for those minima, is established here.
