# Rank-two geometry beyond the wall formula

Later continuation: [algebraic boundedness of each strict CY deformation class](quotient-cone-action.md) upgrades the finite-class conclusions below to boundedness without simple connectedness. The model-finiteness hypotheses remain necessary inputs.

## Result

The finite-birational-group case has a geometric sufficient condition that does not require a fibration or a prescribed complete-intersection presentation.

**Proposition.** Let \(X\) be a smooth projective strict Calabi–Yau threefold with \(\rho(X)=2\). Suppose that it contains two distinct effective prime divisors \(E_1,E_2\) such that

\[
h^0(X,mE_i)=1\qquad(m\geq1,\ i=1,2).
\tag{1}
\]

Then

\[
\overline{\operatorname{Mov}}(X)\setminus\{0\}
\subset\operatorname{Big}(X).
\tag{2}
\]

There are finitely many marked nef chambers, finitely many smooth projective birational models, and finitely many birational automorphisms. Every nef boundary ray of every smooth model is rational and big. In particular none of those models admits a surjective morphism with connected fibers onto a positive-dimensional base of smaller dimension.

The rigidity required here is the precise condition (1), equivalently \(\kappa(E_i)=0\). It is not a claim that the divisors remain effective in every deformation. Simple connectedness is unnecessary for this proposition.

The proof uses effective movable classes, including classes in the **closure** of the movable cone. That distinction is essential: declaring a rigid divisor non-movable would by itself not exclude it from this closure.

## Proof

### Pseudo-effective boundary

Condition (1) makes each \(E_i\) non-big, hence its numerical class lies on the boundary of the pseudo-effective cone. Their classes cannot be positively proportional. Indeed, proportional nonzero integral classes would give positive integers \(a,b\) with \(aE_1\equiv bE_2\). Since \(h^1(\mathcal O_X)=0\), numerically trivial line bundles form a finite group; after replacing \(a,b\) by common multiples, \(aE_1\sim bE_2\). These are distinct effective divisors in the same linear system, contradicting (1).

The pseudo-effective cone is a full-dimensional pointed cone in the two-dimensional divisor space. Its two different boundary rays are therefore exactly those of \(E_1,E_2\):

\[
\overline{\operatorname{Eff}}(X)
=\mathbb R_{\geq0}[E_1]+\mathbb R_{\geq0}[E_2].
\tag{3}
\]

### Exclusion from the closed movable cone

We show that any effective prime divisor \(E\) satisfying (1) has class outside \(\overline{\operatorname{Mov}}(X)\). Suppose otherwise. Its class belongs to

\[
\operatorname{Mov}^{e}(X)
:=\overline{\operatorname{Mov}}(X)
\cap\operatorname{Eff}(X).
\]

[Kawamata, Theorem 2.3](https://arxiv.org/html/alg-geom/9701006) applies to this exact cone and produces a finite sequence of \(E\)-flops after which its strict transform \(E'\) is nef. In particular there is no intervening divisorial contraction that could erase \(E\). One can also see why such a contraction is excluded: its contracted divisor would be covered by curves on which \(E\) has negative degree, incompatible with \([E]\) being a limit of movable classes. The theorem packages this observation together with termination.

Write \(Y\) for the resulting minimal model. It is enough here that \(Y\) is terminal and \(\mathbb Q\)-factorial; smoothness of intermediate models is not needed. Smallness identifies sections of all sufficiently divisible multiples:

\[
H^0(Y,mE')\cong H^0(X,mE).
\tag{4}
\]

Thus \(E'\) remains a nonzero effective prime divisor and \(\kappa(E')=0\). Choose a sufficiently small positive rational number \(\epsilon\), so that \((Y,\epsilon E')\) is klt. Since \(K_Y\sim_{\mathbb Q}0\), the divisor \(K_Y+\epsilon E'\) is nef. Three-dimensional log abundance makes it semiample; hence a positive multiple of \(E'\) is basepoint free. This is also the effective-nef abundance input used in [Kawamata, Proposition 2.4](https://arxiv.org/html/alg-geom/9701006).

A semiample divisor of Iitaka dimension zero has a positive multiple linearly equivalent to zero: the morphism defined by a sufficiently divisible basepoint-free system has point image. A nonzero effective divisor on a connected projective variety cannot have such a multiple. This contradiction excludes \([E]\) from the closed movable cone.

Apply this to both \(E_i\). Equation (3) then implies (2): a nonzero non-big movable class would have to lie on one of those two excluded boundary rays.

### Chamber finiteness

Intersect \(\overline{\operatorname{Mov}}(X)\) with a positive affine normalization. The resulting closed interval is compact and lies inside the big cone. The marked chamber decomposition is locally finite there by [Kawamata, Theorem 2.6](https://arxiv.org/html/alg-geom/9701006). A finite subcover therefore meets every chamber, giving finitely many marked models.

The nef cone is locally rational polyhedral inside the big cone, by the same paper's Theorem 1.9. Consequently the finitely many chamber boundaries are rational, and their union is the closed movable cone. Any birational self-map permutes the two primitive integral generators of its outer rays. Its action on \(N^1(X)\) has order at most two. The kernel fixes an ample numerical class; a small self-map with an ample strict transform is regular. After taking a multiple to eliminate numerically trivial torsion, it preserves an ample line bundle. Its automorphism group is finite because \(H^0(T_X)\cong H^0(\Omega_X^2)=0\). Thus \(\operatorname{Bir}(X)\) is finite.

Finally, a morphism to a smaller positive-dimensional base would pull an ample base divisor back to a nonzero nef non-big class, contradicting (2).

## Rational boundary variant

There is a weaker hypothesis giving the same chamber finiteness conclusion:

\[
\overline{\operatorname{Eff}}(X)
\text{ has two rational boundary rays}
\quad\Longrightarrow\quad
\text{finitely many marked nef chambers}.
\tag{5}
\]

Unlike the two-divisor proposition, this allows non-big nef classes and fibrations. To prove it, use the [directed-wall argument](rank-two-orbit.md#infinite-endpoint): any infinite chain in rank two accumulates at an irrational non-big movable ray. A non-big pseudo-effective ray lies on the pseudo-effective boundary, whose two rays are rational by hypothesis. This is impossible.

For clarity, the numerical part of that argument uses primitive integral wall functionals \(\ell_i\), positive integers \(M_i\), and an accumulation class \(R\) to obtain

\[
\sum_i M_i|\ell_i(R)|\leq\frac{c_2(X)\cdot R}{2}.
\]

If \(R\) were rational, scaling it to a nonzero integral class would make each summand a positive integer. Local finiteness in the big cone forces the accumulation ray to be non-big. Thus no effectivity or semiampleness assumption at a rational boundary is hidden in (5).

One divisor satisfying (1) closes only one possible end of the chamber interval. Without additional input at the other end, the irrational non-big accumulation mechanism remains available.

## Rational-hull bridge

The deformation theorem needed below is formulated for

\[
\operatorname{Mov}^{+}(X)
=\operatorname{Conv}\bigl(
\overline{\operatorname{Mov}}(X)\cap N^1(X)_{\mathbb Q}
\bigr),
\]

not for \(\operatorname{Mov}^{e}(X)\). In rank two that distinction can be handled directly.

**Lemma.** If the action of \(\operatorname{Bir}(X)\) on \(\operatorname{Mov}^{+}(X)\) has a rational polyhedral fundamental domain, then \(X\) has finitely many smooth projective birational models up to isomorphism.

If \(\operatorname{Bir}(X)\) is infinite, [Lazić–Peternell, Theorem 4.5](https://arxiv.org/html/1207.3653v3) supplies the full effective cone result and model finiteness, as explained in the [rank-two orbit note](rank-two-orbit.md#status).

If \(\operatorname{Bir}(X)\) is finite, write the rational-hull cone as the finite union of translates of its closed rational polyhedral fundamental cone. This union is closed and convex, and equals the cone generated by finitely many rational generators. Rational points in the open movable cone are dense, so

\[
\overline{\operatorname{Mov}}(X)
=\overline{\operatorname{Mov}^{+}(X)}
=\operatorname{Mov}^{+}(X).
\]

Its two boundary rays are rational. The directed-wall argument just recalled gives finitely many marked chambers. This proves the lemma without identifying the rational-hull cone with the effective cone at its boundary.

In the two-divisor proposition, the closed movable cone is rational polyhedral and \(\operatorname{Bir}(X)\) acts on it through a group of order at most two. The whole cone, or one half cut by the rational bisector when the rays are interchanged, supplies a rational polyhedral fundamental domain. Hence that proposition verifies the hypothesis of this lemma.

## Deformation saturation

Let \(f:\mathcal X\to T\) be a smooth projective family of strict Calabi–Yau threefolds over an irreducible smooth complex variety of finite type. Suppose \(\rho(\mathcal X_t)=2\), and that one fiber is deformation-equivalent to a rank-two threefold for which the \(\operatorname{Mov}^{+}\) cone conjecture holds. A fiber with the two divisors in (1) is one sufficient source of this hypothesis.

**Corollary.** All smooth projective birational models of all fibers of \(f\) together meet only finitely many smooth deformation classes. If the fibers are simply connected, this entire birational saturation is bounded.

Here is the complete bridge. [Lutz, Theorem 1.1](https://arxiv.org/html/2410.05949v3) makes the \(\operatorname{Mov}^{+}\) cone conjecture invariant under smooth deformation. Thus it holds for every complex fiber. Strictness makes the Picard rank constant, since all degree-two cohomology classes have type \((1,1)\). The preceding lemma gives model finiteness for a very general fiber. A geometric generic fiber is isomorphic to a very general complex fiber after an isomorphism of their algebraically closed fields; this is the field-identification step in the proof of [Lutz, Proposition 6.9](https://arxiv.org/html/2410.05949v3). It transfers model finiteness to the geometric generic fiber and does not need the finite-generation hypothesis used later in that proposition to descend an entire automorphism group.

The [generic-model proposition](generic-orbit.md) now applies: if the geometric generic fiber has \(m\) smooth birational models, the whole fiberwise birational saturation meets at most \(m\) deformation classes. The algebraic extension argument there allows an individual special-fiber model to extend after its own pointed étale neighborhood. No persistence assumption on the original rigid divisors is needed.

For simply connected rank-two fibers, these finitely many deformation classes give finitely many integral cubic and \(c_2\) forms. [Wilson, Theorem 0.3](https://arxiv.org/abs/1706.01268) bounds the threefolds with each fixed pair, proving the boundedness assertion. Birational smooth models remain simply connected.

There is a further consequence for an entire deformation class, rather than a previously chosen source family. Let \(X_*\) be a simply connected rank-two strict Calabi–Yau threefold satisfying the \(\operatorname{Mov}^{+}\) cone conjecture. Its entire smooth deformation class is bounded by Wilson's theorem, because those two integral forms are fixed. Cover that class by finitely many smooth finite-type source families, using smooth strata of bounded Hilbert families. Each relevant stratum consists of varieties in the same deformation class. Applying the corollary to these finitely many families gives

\[
\boxed{\begin{gathered}
\{Y:\ Y\text{ smooth projective and birational to some }X\sim_{\mathrm{def}}X_*\}\\
\text{has finitely many smooth deformation classes and is bounded.}
\end{gathered}}
\tag{6}
\]

The argument for (6) establishes one birational saturation of the entire deformation class. The subsequent [closure deduction](rank-two-closure.md) supplies the additional reverse-extension argument and proves that deformation and smooth birational saturation commute. Thus this same set is the full closure under arbitrary finite alternation of the two operations, and is bounded in the stated simply connected rank-two scope. That extension uses the new closure proof; it is not part of the one-step argument above.

## Example with two divisorial ends

A concrete example comes from [Lai–Wang, Theorem 5.2(iii) and Remark 5.4](https://arxiv.org/html/2101.04093v2). Take

\[
M=\mathbb P^4,\qquad
\mathcal F=\mathcal O(3)\oplus\mathcal O(1),\qquad
\mathcal E=\mathcal O(1)\oplus\mathcal O.
\]

A general morphism \(\mathcal E^{\vee}\to\mathcal F\) defines a smooth rank-two Calabi–Yau threefold \(X_{\mathcal F}\subset\mathbb P(\mathcal F)\). With quotient tautological class \(L\) and hyperplane pullback \(H\), its equations have classes \(L+H,L\). Its nef cone is generated by \(H,L-H\). Transposing the determinantal presentation gives its flop \(X_{\mathcal E}\), with the other nef chamber generated, in the original divisor space, by \(H,5H-L\). Both outer rays induce divisorial contractions to points. The exceptional surfaces are \(\mathbb P^1\times\mathbb P^1\) on \(X_{\mathcal F}\) and a smooth cubic surface on \(X_{\mathcal E}\).

Each such exceptional surface \(S\) satisfies (1). Adjunction gives \(\mathcal O_S(S)\cong K_S\), which is anti-ample. The sequence

\[
0\longrightarrow\mathcal O_X((m-1)S)
\longrightarrow\mathcal O_X(mS)
\longrightarrow\mathcal O_S(mK_S)
\longrightarrow0
\]

therefore makes \(h^0(mS)=h^0((m-1)S)=1\). Transform the second surface back to \(X_{\mathcal F}\); equation (4) preserves this property. Their numerical classes there are respectively \(L-3H\) and \(4H-L\), so they are distinct.

The cited theorem already identifies the two models of this example. Its use here is to exhibit the geometric hypothesis and apply the broader deformation-saturation deduction. Both defining divisors on \(\mathbb P(\mathcal F)\) are ample, so Lefschetz also makes the threefold simply connected. Consequently (6) applies to its entire deformation class. This example is outside the earlier template with trivial \(\mathcal E\) over \(\mathbb P^1\times M\), whose opposite end has a K3 fibration.

## Sectioned elliptic case

A complementary elementary case closes one end by a rigid divisor and the other by a fibration. Suppose \(\rho(X)=2\) and \(f:X\to B\) is an elliptic fibration with a section \(S\), where \(B\) is smooth, \(\rho(B)=1\), and \(-K_B\equiv rH\) is ample. Set

\[
L=f^*H,\qquad P=S+rL.
\]

Adjunction identifies \(S|_S\) with \(K_B\), so \(P|_S\equiv0\). For any curve outside \(S\), both \(S\cdot C\) and \(L\cdot C\) are nonnegative. Thus \(P\) is nef. Testing a divisor \(aS+bL\) on a general fiber and on a curve in \(S\) gives respectively \(a\geq0\) and \(b-ra\geq0\). Consequently

\[
\operatorname{Nef}(X)=\mathbb R_{\geq0}L+\mathbb R_{\geq0}P.
\]

The intersection identities \(S^3=K_B^2\), \(S^2L=K_B\cdot H\), \(SL^2=H^2\), and \(L^3=0\) give \(P^3=K_B^2>0\). Basepoint freeness makes \(P\) semiample; its birational contraction collapses \(S\) to a point and is therefore divisorial. The other extremal contraction is the fibration defined by \(L\). Neither extremal contraction is small, so no flop can start from \(X\). By [Kawamata's connectivity theorem, Theorem 1](https://arxiv.org/abs/0704.1013), \(X\) is its birational class's unique smooth projective minimal model.

In particular the movable cone is this rational nef cone, so the deformation-saturation corollary applies. A genus-one fibration without a section does not have the identity \(S|_S=K_B\); a multisection introduces ramification and does not justify the same argument.

## Genus-zero limitation

The geometric criterion does not resolve rank-two classes with irrational pseudo-effective boundary. One additional calculation explains why ordinary genus-zero divisor associativity does not remove the [formal fan obstruction](formal-rank-two-fan.md).

Choose bases \(D_i\in H^2(X)\) and \(E^i\in H^4(X)\) dual under the Poincaré pairing, and let \(p\) be the point class. In the even quantum cohomology restricted to divisor parameters, the dimension and unit axioms leave products of the form

\[
D_i\star D_j=\sum_k C_{ijk}(t)E^k,
\qquad D_i\star E^j=\delta_i^j p.
\tag{7}
\]

All other products of positive-degree even classes vanish except those forced by (7); the unit acts as usual. Positive curve degree does not correct the second product because its potentially nonzero three-point invariant has a unit insertion. Associativity on three divisors is merely

\[
(D_i\star D_j)\star D_k=C_{ijk}p
=C_{jki}p=D_i\star(D_j\star D_k),
\]

which follows from symmetry. Every other check involving only positive-cohomological-degree even classes vanishes by degree. Equivalently, with unit coordinate \(t_0\), divisor coordinates \(t_i\), dual coordinates \(s_i\), and point coordinate \(t_p\), the potential

\[
\Phi=\frac12t_0^2t_p+t_0\sum_i t_is_i+f(t_1,t_2)
\tag{8}
\]

satisfies the corresponding WDVV equations for an arbitrary function or formal series \(f\), with \(C_{ijk}=\partial_i\partial_j\partial_k f\). This is the restricted even-sector form of Calabi–Yau threefold quantum cohomology discussed in [Dubrovin's Cargèse notes, §1 after equation (1.18)](https://people.sissa.it/~dubrovin/Papers/1999/cargese.pdf); the algebraic verification above is independent of any enumerative realization.

In particular, adding one fixed global cubic to every chamber prepotential leaves these WDVV equations intact, just as it leaves the flop jumps intact. Our formal fan adds \(6Q_0L_0\) to the chamber intersection cubics, or \(Q_0L_0\) to their conventionally normalized classical prepotentials. Neither local curve multiplicities, their positivity and integrality, nor these divisor-sector WDVV equations rule out that operation.

This constructs neither a variety nor a Gromov–Witten theory. Higher-genus constraints, a full geometric realization, or additional global structure may still exclude the formal fan. The positive result established here uses actual rigid divisors to exclude the irrational non-big accumulation end; it does not establish that every rank-two threefold has such divisors or rational pseudo-effective boundary.
