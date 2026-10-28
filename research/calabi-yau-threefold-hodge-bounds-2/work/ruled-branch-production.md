# Global production from the ruled cubic branch

Date: 2026-10-28. Starting state: `609cf17`. Status: new source section comparison, target separation, and conditional global contraction or fibration theorem, with proofs below; pending separate mathematical review. The incidence condition used for the operation is stated explicitly. The finite even point-cluster sector is unchanged, and no arbitrary resolution or unrestricted Hodge-bound claim is made.

## Setting and result

Let $X$ be a strict smooth projective Calabi–Yau threefold, put $F=\mathbf C(X)$, and let $R\subset F$ be a non-Galois cubic subfield with a rationally connected projective model. Let $L/R$ be the normal closure, with group $G=S_3$ and source stabilizer $H=C_2$. Write

$$
Z=\operatorname{Norm}_L(X)\longrightarrow X,
\qquad q_*\mathcal O_Z=\mathcal O_X\oplus N^{-1},
\qquad b\in H^0(X,N^2),
\qquad B=(b=0)\text{ reduced}.
\tag{1}
$$

For the target operation, retain the actual adjoint diagram of [the excess-boundary construction](excess-boundary-production.md):

$$
\pi:W\to X,\qquad f:W\to Q,
\qquad K_W^{\Omega}=f^*C+Z_W,
\qquad C,Z_W\ge0,
\tag{2}
$$

where $Q$ is smooth and rationally connected, $C$ is an effective Cartier divisor, $h^0(Q,mC)=1$, and $f^*C$ is exceptional over $X$. Its residual sub-boundary satisfies

$$
\Lambda=\Delta-\frac13f_*Z_W,
\qquad K_Q+\Lambda\sim_{\mathbf Q}C,
\qquad A_{Q,\Lambda}\ge\frac13.
\tag{3}
$$

Use a target where the full branch support and $\operatorname{Supp}\Lambda$ are simple normal crossing, as in the inherited cubic preparation. When effectivity is required below, it is required on this same model.

There are three conclusions.

**Source comparison.** Decompose the source branch as $B=B_0+B_+$ according to target coefficient $0$ or $1/3$. There is an actual effective divisor $A$ on $X$ with

$$
\boxed{B_+\sim B_0+2A,\qquad N\sim B_+-A.}
\tag{4}
$$

The divisor $B_+$ is the full pole divisor of the canonical ratio $u$, and its selected pencil has no fixed prime. In particular $B_+\ne0$ and

$$
\boxed{\kappa(X,B)=\kappa(X,B_+),\qquad
\frac{\operatorname{vol}(L)}{[L:F]}
\le\operatorname{vol}_X(B_+).}
\tag{5}
$$

Thus a nonbig $B_+$ produces a fibred smooth Calabi–Yau flop model. No bound for its volume in the big case is inferred.

**Target separation.** Assume $\Lambda\ge0$. Let $T$ be the reduced union of all transposition components whose residual conjugate-form orders are $(1,1,1)$ after removing the common pullback of $C$. This union includes every target image of $B_0$ and can include additional components contained in $C$. Then

$$
\boxed{T\cap(B_{\mathrm{full}}-T)=\varnothing,\qquad
\kappa(Q,T)\le1.}
\tag{6}
$$

The invariant canonical pencil is a morphism on a neighborhood of $T$ and takes the constant value $1$ there. Without effectivity, a crossing of the $(1,1,1)$ type with either other nonnegative transposition type forces an actual unbranched prime with coefficient at most $-1/3$ in $\Lambda$.

**Global operation.** Suppose $T\ne0$, $\Lambda\ge0$, and, in addition,

$$
\boxed{T\cap\operatorname{Supp}C=\varnothing.}
\tag{7}
$$

There is an actual projective target program, preserving the fields $F\supset R$ and $L\supset R$, with the following alternatives.

* If $\kappa(Q,T)=0$, it contracts every component of $T$. After the excess $C$ is contracted, this program is crepant for the effective log Calabi–Yau pair. The only possible remaining unmarked branch is the reverse zero type $(3,0,0)$.
* If $\kappa(Q,T)=1$, it produces a target fibration over $\mathbf P^1$ with every full branch component vertical. Consequently $\kappa(L)=1$, and the original source belongs to the uniformly bounded fibred class.

In the first alternative, if all reverse zero components were contained in $C$, the resulting pair marks every retained full branch component and the existing marked-boundary theorem gives a uniform source Hodge bound as well.

The condition (7) is sufficient and has not been produced universally. It is stronger than the generic fact that a source-visible branch component is not a component of $C$. It controls their actual intersections, which is exactly what is needed to preserve the new support geometry through the excess contraction.

The parallel [finite-model absorption theorem](effective-boundary-production.md) gives a different useful result: it absorbs the direct-zero canonical contribution by a section inequality without contracting that support. Its remaining unmarked contribution is the same reverse zero type identified here. The present note supplies the separation and actual contraction-or-fibration operation under (7); it does not replace the finite-model comparison by an unsupported source-trace volume equality.

## The actual source section

Normalize the conjugate source volume forms so that

$$
\Omega_1+\Omega_2+\Omega_3=0,
\qquad H\text{ fixes }\Omega_1\text{ and exchanges }\Omega_2,\Omega_3.
$$

The standard anti-invariant form $\eta=\Omega_2-\Omega_3$ pushes to the dualizing sheaf of the original normal Gorenstein cover. Thus the [global contact construction](conductor-field-descent.md#a-contact-lemma-that-does-not-require-normality) supplies

$$
s\in H^0(X,N),
\qquad \eta=s\,\frac{\Omega_1}{y},
\qquad y^2=b,
\qquad u=\left(\frac{\eta}{\Omega_1}\right)^2=\frac{s^2}{b}.
\tag{8}
$$

At a prime of $B_+$, the three form orders upstairs are $(1,0,0)$. The two order-zero leading terms cancel in their sum and add in their difference. Hence $\eta$ has order zero, and (8) gives $\operatorname{ord}_{B_+}(s)=0$.

At a prime of $B_0$, the three orders are $(1,1,1)$. Inertia fixes their order-one leading terms, whereas $\eta$ is anti-invariant. Its order is consequently even and at least two. Equation (8) gives $\operatorname{ord}_{B_0}(s)\ge1$. These are the source-visible cases of the inherited trace classification; the companion of a $B_0$ prime is the ordinary blowup valuation of a source curve.

Therefore

$$
\operatorname{div}(s)=B_0+A,\qquad A\ge0,
$$

where $A$ has no $B_+$ component, though it can have further $B_0$ multiplicity. Since $B_0+B_+\sim2N$, this proves (4). More precisely,

$$
\boxed{\operatorname{div}(u)=B_0+2A-B_+.}
\tag{9}
$$

The effective zero and pole divisors in (9) have no common component. The function is nonconstant because the conjugate forms span the standard representation. Its pole divisor $B_+$ is therefore nonempty and has a movable pencil.

The inequalities $B_+\le B$ and $2B_+-B\sim2A\ge0$ give both Iitaka comparisons in (5). For the volume statement, canonical sections on a smooth model of $L$ inject into reflexive pluricanonical sections on $Z$. Finite duality gives

$$
H^0(Z,\omega_Z^m)=H^0(X,N^m)\oplus H^0(X,N^{m-1}).
$$

Thus $\operatorname{vol}(L)\le2\operatorname{vol}_X(N)$. Multiplication by the effective section of $mA$ injects $H^0(X,mN)$ into $H^0(X,mB_+)$, proving (5).

If $B_+$ is nonbig, its movable pencil gives $1\le\kappa(B_+)\le2$. The supplied ordinary effective-pair program, followed by abundance, is the established movable-divisor construction of a smooth Calabi–Yau flop model with a semiample transform. This gives the stated genuine fibration. A bounded value of $\operatorname{vol}(B_+)$ would instead suffice through the normalized-cover-volume theorem. Neither value is bounded here in the remaining big case.

## Residual orders on the prepared target

Let $p:Y=\operatorname{Norm}_L(Q)\to Q$ be the finite Galois normalization. Remove the common Cartier pullback $p^*C$ from each conjugate form. Locally these residual forms are sections of

$$
\omega_Y^{[1]}\otimes p^*\mathcal O_Q(-C).
\tag{10}
$$

They are regular in codimension one by (2), and hence define reflexive sections. Near a transposition branch stratum, $Y$ is locally a disjoint union of normal double-cover hypersurfaces; (10) is invertible there and the sections are regular everywhere on that neighborhood.

At a transposition component $D$, put $c_D=\operatorname{mult}_D C$ and

$$
z_u=A_X(v_u)-1-c_D,
\qquad z_r=A_X(v_r)-1-2c_D.
$$

Both are nonnegative integers. The coefficient and residual form orders are

$$
\lambda_D=\frac{1-z_u-z_r}{3},
\qquad (2z_u+1,z_r,z_r).
\tag{11}
$$

If $\Lambda\ge0$, there are exactly three possibilities:

| Type | $(z_u,z_r)$ | Residual form orders | $\lambda_D$ |
| --- | --- | --- | --- |
| Positive | $(0,0)$ | $(1,0,0)$ | $1/3$ |
| Direct zero | $(0,1)$ | $(1,1,1)$ | $0$ |
| Reverse zero | $(1,0)$ | $(3,0,0)$ | $0$ |

The distinguished index is the form fixed by the local transposition. The direct zero union is $T$.

At an unbranched target prime, effectivity forces all residual form orders to be zero: its coefficient is minus one third of the sum of the nonnegative residual source orders, with residue degrees included. At an inertia-three prime, nonnegativity and the trace-character restriction leave coefficients $1/3$ or $2/3$; there is no zero-coefficient inertia-three case.

For a source-visible direct zero prime, $c_D=0$ and $(A_u,A_r)=(1,2)$. But a direct zero prime with $c_D>0$ has

$$
(A_u,A_r)=(c_D+1,2c_D+2).
\tag{12}
$$

It is entirely exceptional over the original source. This is why the full union $T$, rather than just the images of $B_0$, must be retained in the separation and contraction statements.

## Cartier parity separates the full zero-type union

At a normal-crossing branch stratum, the local inertia generators commute. An abelian subgroup of $S_3$ containing a transposition is that order-two subgroup. Therefore a transposition component cannot meet an inertia-three component, and intersecting transposition components have the same local transposition.

Consider the generic intersection of two transposition components. The local connected cover is

$$
z^2=xy,
\tag{13}
$$

times a smooth parameter. Let $R_x,R_y$ be its ramification primes. A Cartier divisor supported only on these primes has coefficients of the same parity. Indeed, pull back to the local smooth cover with $x=a^2$, $y=b^2$, and $z=ab$. A local equation with divisor $mR_x+nR_y$ becomes $a^mb^n$ times a unit. Invariance under $(a,b)\mapsto(-a,-b)$ forces $m+n$ even.

If one component has residual type $(1,1,1)$ and the other has either $(1,0,0)$ or $(3,0,0)$, choose one of the two exchanged forms. Its residual divisor has coefficients $(1,0)$ at $R_x,R_y$. Under $\Lambda\ge0$ there are no other residual zeros over an unbranched target prime. There is no third branch component through the generic intersection. The parity condition is therefore impossible.

This proves the first part of (6), globally including intersections with $C$: the common pullback was already removed in (10). Equivalently, if such a mixed crossing occurs without assuming effectivity, an additional local zero prime is required. Its target image is unbranched and its residual order is positive, so

$$
\boxed{\lambda_D\le-1/3}
\tag{14}
$$

at that actual target prime. A common factor from $C$ cannot repair the residual parity mismatch.

## The canonical pencil is regular near this support

Choose a point of $T$. By separation, the only nearby full branch components are direct zero components, all with the same transposition. The connected local cover has the form

$$
z^2=x_1\cdots x_k,\qquad 1\le k\le3.
$$

Its total reduced ramification divisor is $(z=0)$. Each residual form in (10) has exactly this divisor near the point. Dividing by its local equation and a dualizing generator gives three units $a_1,a_2,a_3$ with $a_1+a_2+a_3=0$.

Choose the distinguished index so inertia fixes the first form. The product of $z$ with a double-cover dualizing generator is invariant. Thus $a_1$ is invariant and the other two units are exchanged. Their difference is an anti-invariant regular function, hence has the form $zh$ with $h$ pulled from the base. Consequently the local standard ratio is

$$
t=\frac{a_2-a_3}{a_1}=\frac{zh}{a_1},
\qquad u=t^2.
$$

The invariant quotient function

$$
\boxed{j=\frac{27(1-u)^2}{(u+3)^3}}
\tag{15}
$$

is regular and equals $1$ on the local zero-type support. Since $j$ is $S_3$-invariant, these local conclusions give a morphism $j:Q\to\mathbf P^1$ on a neighborhood of the entire $T$.

Resolve this rational pencil with centres outside that neighborhood. The strict transform of $T$ is then vertical over the curve, and its pullback acquires no exceptional component. Its section ring is unchanged. A rational section with poles only along a multiple of this vertical support restricts to a regular function on the proper normal generic fibre; after Stein factorization it is a constant in the base function field. Hence its pole field has transcendence degree at most one. This proves $\kappa(Q,T)\le1$.

The statement concerns the whole direct-zero support on this target. Contracting a divisor which meets it can discard extra prime inequalities and increase the section ring. That transport issue is addressed by the explicit condition (7), not ignored.

## A global excess contraction away from the support

Assume (7). Apply the supplied ordinary minimal-model theorem and log abundance to $(Q,\Lambda)$, in precisely the effective-pair scope used in [the marked-boundary MMP](excess-boundary-production.md#the-effective-marked-pair-mmp). The adopted sources are the ordinary-pair corollary and abundance theorem dated 2026-09-24 at source commit `1581d4cbdd69a0faf34b2089614fe2a814316a6a`.

Every negative extremal curve for $K_Q+\Lambda\sim_{\mathbf Q}C$ is contained in $\operatorname{Supp}C$. Consequently the program is an isomorphism near $T$: divisorial contractions and flips are supported in $C$, which remains disjoint from that neighborhood. Let

$$
(Q,\Lambda)\dashrightarrow(Q_0,\Lambda_0)
$$

be its good minimal model. The inherited rigidity $\kappa(C)=0$ makes

$$
K_{Q_0}+\Lambda_0\sim_{\mathbf Q}0,
\qquad C_0=0.
\tag{16}
$$

Let $T_0$ be the transform of $T$. It is still Cartier and simple normal crossing on the unchanged smooth neighborhood. It is disjoint from the other full branch support. Moreover,

$$
\boxed{R(Q_0,T_0)=R(Q,T),\qquad \kappa(Q_0,T_0)\le1.}
\tag{17}
$$

To verify the ring equality, a function with poles only on $T_0$ is regular on its complement. Its pullback is regular on every contracted divisor because the contraction is away from $T$. Conversely, proper birational pushforward to a normal target descends regular functions away from that support. Apply this on each divisorial step and on the two normal contraction models of a flip. No exceptional inequality near the allowed pole support is lost.

## A crepant program on the entire zero support

Choose $\epsilon=1/6$ and run the ordinary program for

$$
(Q_0,\Lambda_0+\epsilon T_0),
\qquad
K_{Q_0}+\Lambda_0+\epsilon T_0
\sim_{\mathbf Q}\epsilon T_0.
\tag{18}
$$

This pair is klt: the old pair is uniformly klt, and the new divisor is simple normal crossing in a smooth neighborhood disjoint from the old boundary. Its adjoint is effective. The adopted minimal-model and abundance inputs give a good minimal model $(Q_1,\Lambda_1+\epsilon T_1)$.

Every negative curve lies in $T_0$, and the program remains an isomorphism near every other branch component. It extracts no divisor. It is crepant for the old pair $(Q_0,\Lambda_0)$, since that pair has rationally trivial adjoint; compatible canonical divisors keep

$$
K_{Q_1}+\Lambda_1\sim_{\mathbf Q}0.
\tag{19}
$$

If $\kappa(T_0)=0$, semiampleness makes $T_1\sim_{\mathbf Q}0$. An effective rationally trivial divisor on a projective variety is zero. Thus every component of $T$ has been contracted. The retained full branch data have not changed at any other prime. Nonnegative coefficients and the cubic trace table show that only reverse-zero components can remain unmarked.

If those reverse-zero components were all contained in $C$, they disappeared in the first program. The retained branch is then fully marked, and the existing [marked-boundary canonical-volume argument](excess-boundary-production.md#bounded-normal-closure-volume-with-retained-excess) gives the source Hodge bound.

Suppose instead $\kappa(T_0)=1$. A generated divisible multiple of $T_1$ defines a morphism with connected fibres

$$
g:Q_1\longrightarrow\mathbf P^1.
\tag{20}
$$

The base is rational because $Q_1$ is rationally connected. The effective divisor $T_1$ is a positive rational combination of full fibres, since its defining section is a pullback from this base. Every other full branch component is still disjoint from $T_1$. A proper horizontal divisor would meet every fibre, so every full branch component is vertical for (20), including any retained reverse-zero component.

Normalize $Q_1$ in $L$, and denote the finite map by $p_1:Y_1\to Q_1$. Let $\Theta_1$ be its full branch boundary. At retained primes, $0\le\Lambda_1\le\Theta_1$, and finite ramification with (19) gives

$$
\boxed{K_{Y_1}\sim_{\mathbf Q}p_1^*(\Theta_1-\Lambda_1).}
\tag{21}
$$

The right side is effective and vertical for $g\circ p_1$. Its section field has transcendence degree at most one, by the same proper-generic-fibre argument used above. Pluricanonical sections on a smooth model of $L$ inject into the reflexive pluricanonical sections on this finite normal model, so $\kappa(L)\le1$. The standard canonical representation supplies two independent canonical forms, hence $\kappa(L)\ge1$. Therefore

$$
\boxed{\kappa(L)=1.}
\tag{22}
$$

The inherited [positive nonmaximal normal-closure theorem](non-general-type-normal-closure.md#positive-nonmaximal-kodaira-dimension) now produces a fibred smooth Calabi–Yau flop model of the original $X$ and gives the uniform Hodge bound. No canonical-singularity assumption on $Y_1$ was used to obtain the upper bound in (22).

## The source conductor that remains

Neither residue-field equality with an ordinary curve blowup nor (4) proves a negative intersection for the whole source divisor $B_0$. The missing contribution can be displayed exactly.

Take an embedded resolution $\mu:\widetilde X\to X$ which also resolves a ruling of each source component $D_i\subset B_0$. Write

$$
K_{\widetilde X}^{\Omega}=\sum_E a_EE,
\qquad
\mu^*B_0=\sum_j\widetilde D_j+\sum_E m_E(B_0)E.
$$

Let $f_i$ be a general ruling fibre on the smooth $\widetilde D_i$, and let $\ell_i=\mu_*f_i$ be its covering curve class on $D_i$. Adjunction gives

$$
\boxed{
B_0\cdot\ell_i
=-2+
\sum_{j\ne i}\widetilde D_j\cdot f_i
+\sum_E\bigl(m_E(B_0)-a_E\bigr)E\cdot f_i.
}
\tag{23}
$$

The last sum records the later horizontal resolution and conductor contribution. The ordinary companion has log discrepancy two at its own generic curve valuation, but this gives no upper bound on $m_E(B_0)-a_E$ for the further valuations in (23). The section relation only gives $v_E(s)\ge m_E(B_0)$, which is additional vanishing rather than an upper bound for that correction.

The target separation narrows the possible location of this unresolved geometry. It can occur inside a connected direct-zero cluster which meets $C$, or in the birational graph between that prepared target and the original source. It does not arise from an allowed crossing with a different nonnegative branch type on the prepared model.

Thus the new unconditional outputs are the global source support comparison and the negative-prime witness for mixed branch adjacency. Under the same-model effectivity and incidence condition (7), they lead to an actual program contracting the full direct-zero support or to a bounded fibred sector. Effectivity itself, avoidance of $C$, the reverse-zero support in the contraction alternative, and arbitrary positive-dimensional source conductor remain open.
