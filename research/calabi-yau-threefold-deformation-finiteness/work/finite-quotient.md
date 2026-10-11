# Finite quotient reduction

Date: 2026-10-12. Status: proved conditional order and numerical reductions, including a complete boundedness result for rank-one quotients; the general equivariant deformation step remains open in this investigation.

## Result

Let a strict Calabi–Yau threefold mean a smooth connected complex projective threefold with trivial canonical bundle and \(H^1(\mathcal O)=H^2(\mathcal O)=0\), as in the input. Suppose a collection \(\mathscr Y\) of simply connected such threefolds occupies finitely many of the input's smooth deformation classes.

The following conclusions hold for all free finite holomorphic actions on members \(Y\in\mathscr Y\).

1. The group orders are uniformly bounded, including when \(e(Y)=0\). A bound comes from integral degree-two cohomology and the holomorphic Euler characteristics of line bundles, and requires no bounded family of ample polarizations.
2. For those actions preserving the holomorphic three-form, the quotients \(X=Y/G\) have only finitely many integral isomorphism types of the cubic intersection form and the \(c_2\)-pairing on \(H^2(X,\mathbb Z)/\mathrm{torsion}\).
3. The quotients with \(\rho(X)=1\) are algebraically bounded, and therefore have finitely many deformation classes in the precise relation of the input. The covering threefolds may have any Picard rank.

The proof gives an explicit divisibility bound
\[
|G|\mid
\iota_\chi(Y)^2\,
\bigl|\mathrm{GL}_{b_2(Y)}(\mathbb F_3)\bigr|,
\qquad
\iota_\chi(Y)=
\gcd\{\chi(Y,L):L\in\operatorname{Pic}(Y)\}>0.
\]
Here \(\iota_\chi\) is an Euler index, distinct from the minimum ample cube used in [the numerical route](numerical-route.md).

These conclusions improve the finite-cover step in [the fundamental-group reduction](quotient-reduction.md). They do not establish that finitely many simply connected deformation classes imply finitely many quotient deformation classes in arbitrary Picard rank. The remaining problem is to control ample cones or equivariant families after the numerical data have been reduced to a finite list.

## An invariant line-bundle lemma

**Lemma.** Let a finite group \(K\) act freely on a connected smooth projective variety \(Y\), and let \(L\) be a \(K\)-invariant line bundle. Then
\[
|K|\mid \chi(Y,L)\chi(Y,L^\vee).
\]
If \(K_Y\simeq\mathcal O_Y\), this implies
\[
|K|\mid \chi(Y,L)^2.
\]

**Proof.** Choose isomorphisms
\[
\phi_g:g^*L\xrightarrow{\sim}L,\qquad g\in K.
\]
Their failure to satisfy the linearization cocycle condition consists of nonzero constant scalars: every automorphism of a line bundle over the connected projective \(Y\) is scalar. On
\[
M=p_1^*L\otimes p_2^*L^\vee
\quad\text{over }Y\times Y,
\]
use the isomorphisms induced by \(\phi_g\) on the first factor and \((\phi_g^{-1})^\vee\) on the second. The scalar errors cancel. These maps therefore define a genuine linearization of \(M\) for the diagonal \(K\)-action; rescaling a chosen \(\phi_g\) has no effect on this product linearization.

The diagonal action is free. Consequently
\[
q:Y\times Y\longrightarrow Z=(Y\times Y)/K
\]
is a finite étale quotient of degree \(|K|\), and \(M=q^*N\) for a line bundle \(N\) on \(Z\). The quotient exists as a projective variety. For the formal quotient and descent statements, see [Stacks, Lemma 66.14.2](https://stacks.math.columbia.edu/tag/07S5) and [Proposition 35.5.2](https://stacks.math.columbia.edu/tag/023T).

Hirzebruch–Riemann–Roch and étaleness give
\[
\begin{aligned}
\chi(Y\times Y,M)
&=\int_{Y\times Y}\operatorname{ch}(q^*N)
                  \operatorname{td}(T_{Y\times Y})\\
&=\int_{Y\times Y}q^*
       \bigl(\operatorname{ch}(N)\operatorname{td}(T_Z)\bigr)\\
&=|K|\chi(Z,N).
\end{aligned}
\]
This is the direct finite-étale consequence of [Hirzebruch, *Arithmetic genera and the theorem of Riemann–Roch for algebraic varieties*, main theorem (M)](https://doi.org/10.1073/pnas.40.2.110). Coherent Künneth gives
\[
\chi(Y\times Y,M)=\chi(Y,L)\chi(Y,L^\vee);
\]
see [Stacks, Lemma 33.29.1](https://stacks.math.columbia.edu/tag/0BEC). This proves the first divisibility. If \(K_Y\) is trivial and \(n=\dim Y\), Serre duality gives
\[
\chi(Y,L^\vee)=(-1)^n\chi(Y,L),
\]
and the square divisibility follows. \(\square\)

An invariant line bundle need not itself admit a \(K\)-linearization. The product construction is exactly what removes that obstruction. No positivity assumption on \(L\) enters the proof.

## Order bound from a deformation class

For a simply connected strict Calabi–Yau threefold \(Y\), the exponential sequence gives
\[
c_1:\operatorname{Pic}(Y)\xrightarrow{\sim}H^2(Y,\mathbb Z).
\]
The right-hand side is torsion-free: the universal coefficient theorem identifies its torsion with the torsion of \(H_1(Y,\mathbb Z)\), which vanishes.

Let a finite group \(G\) act freely on \(Y\), and set
\[
\Lambda=H^2(Y,\mathbb Z),\qquad
K=\ker\bigl(G\longrightarrow\mathrm{GL}(\Lambda)\bigr),\qquad
F=G/K.
\]
Every line bundle is \(K\)-invariant. The lemma therefore gives
\[
|K|\mid\chi(Y,L)^2
\quad\text{for every }L\in\operatorname{Pic}(Y),
\]
hence
\[
|K|\mid\iota_\chi(Y)^2.
\]
The equality between the gcd of the squares and the square of the gcd follows prime by prime. The index is positive because a sufficiently high power of an ample line bundle has positive Euler characteristic.

Write \(b=\operatorname{rank}\Lambda=b_2(Y)\). Every finite subgroup of \(\mathrm{GL}_b(\mathbb Z)\) injects under reduction modulo three. Thus
\[
|F|\mid M_b,\qquad
M_b=\bigl|\mathrm{GL}_b(\mathbb F_3)\bigr|
=\prod_{j=0}^{b-1}(3^b-3^j).
\]
Combining the two divisibilities proves
\[
\boxed{\ |G|\mid\iota_\chi(Y)^2M_{b_2(Y)}.\ }
\]

The congruence fact is [Serre, *Bounds for the orders of the finite subgroups of \(G(k)\)*, Lecture I, §1.2, Lemma 1, p. 5](https://www.college-de-france.fr/media/jean-pierre-serre/UPL3821667391778701726_6___Bounds_for_the_orders.pdf). For completeness, if a nonidentity prime-order matrix in the kernel is written
\[
B=I+3^sC,\qquad s\ge1,\quad C\not\equiv0\pmod3,
\]
then a prime order \(\ell\ne3\) contradicts
\[
(B^\ell-I)/3^s\equiv \ell C\pmod3.
\]
For order \(3\), the identity \(B^3=I\), divided by \(3^{s+1}\), contradicts
\[
C+3^sC^2+3^{2s-1}C^3\equiv C\pmod3.
\]
Any nontrivial finite subgroup of the congruence kernel would contain an element of prime order.

The bound does not use preservation of the holomorphic three-form. That additional hypothesis is needed to put the quotient in the strict Calabi–Yau class.

### Deformation invariance

Under smooth parallel transport, the integral lattice \(\Lambda\), its cubic
\[
\mu(u,v,w)=\int_Y u\cup v\cup w,
\]
and its Chern pairing
\[
c(u)=\int_Y c_2(Y)\cup u
\]
are preserved. Every integral degree-two class remains the first Chern class of a unique line bundle, since \(H^1(\mathcal O)=H^2(\mathcal O)=0\) at every fiber. Riemann–Roch is
\[
\chi(Y,L)=\frac{\mu(c_1(L),c_1(L),c_1(L))}{6}
+\frac{c(c_1(L))}{12}.
\]
Thus the integer \(\iota_\chi(Y)\) is constant on every allowed deformation class. A line bundle transported from an ample bundle on one representative need not remain ample; the lemma does not require it to do so.

For finitely many covering deformation classes, take the maximum of the finitely many integers \(\iota_\chi(Y)^2M_{b_2(Y)}\). This bounds the orders of all free finite actions on all members. In particular, zero topological Euler characteristic creates no order-bound exception.

### A computable refinement

For any line bundle \(L\), put
\[
d=L^3,\qquad a=\chi(Y,L).
\]
Riemann–Roch gives
\[
\chi(Y,L^{\otimes m})
=ma+d\,\frac{m^3-m}{6}.
\]
The gcd of these Euler characteristics, as \(m\) ranges over the integers, is \(\gcd(a,d)\): every value is divisible by that gcd, while \(m=1,2\) give \(a\) and \(2a+d\). Consequently
\[
|K|\mid\gcd(\chi(Y,L),L^3)^2.
\]
Choosing one ample \(L\) on a representative gives a concrete bound usable throughout that deformation class.

If \(\rho(Y)=1\) and \(L\) is the primitive ample generator, every automorphism fixes its class, so \(K=G\) and
\[
\boxed{\ |G|\mid\gcd(\chi(Y,L),L^3)^2.\ }
\]
For a quintic this permits an order dividing \(25\); for an intersection of four quadrics it permits an order dividing \(64\). These are illustrations of the formula, not existence assertions for every permitted order.

## Finitely many quotient forms

**Proposition.** Under the finite-covering-deformation-class hypothesis, the strict Calabi–Yau quotients \(X=Y/G\) have finitely many integral isomorphism types of
\[
\left(H^2(X,\mathbb Z)/\mathrm{torsion},\,\mu_X,\,c_X\right).
\]

**Proof.** It suffices to fix one covering triple \((\Lambda,\mu,c)\). Set
\[
\Gamma=\operatorname{Aut}(\Lambda,\mu,c).
\]
The stabilizer of the rational tensors \(\mu,c\) in \(\mathrm{GL}(\Lambda_\mathbb Q)\) is a linear algebraic group defined over \(\mathbb Q\), and \(\Gamma\) is its integral arithmetic group. By [Borel–Serre, *Théorèmes de finitude en cohomologie galoisienne*, Proposition 3.3(ii), p. 134](https://www.college-de-france.fr/media/jean-pierre-serre/UPL6720771035987925133_Borel_Serre_Theoremes_de_finitude.pdf), the finite subgroups of \(\Gamma\) occupy finitely many conjugacy classes. This theorem does not require the algebraic group to be reductive.

Let
\[
q:Y\longrightarrow X=Y/G,\qquad m=|G|,
\]
and let \(F\subset\Gamma\) be the cohomological image of \(G\). Pullback identifies the free part of \(H^2(X,\mathbb Z)\) with a sublattice
\[
N=q^*\bigl(H^2(X,\mathbb Z)/\mathrm{torsion}\bigr)
\subset\Lambda^F.
\]
Integral transfer gives
\[
q^*\operatorname{tr}(u)=\sum_{g\in G}g^*u=mu
\quad (u\in\Lambda^F).
\]
It follows that
\[
m\Lambda^F\subseteq N\subseteq\Lambda^F.
\]

The order bound gives finitely many \(m\). Arithmetic conjugacy gives finitely many possibilities for \(F\). For each pair \(F,m\), the intermediate lattices \(N\) are finite in number, since they correspond to subgroups of the finite group \(\Lambda^F/m\Lambda^F\).

Under the pullback identification, étaleness gives
\[
\mu_X=\frac1m\mu|_N,\qquad
c_X=\frac1m c|_N.
\]
Hence only finitely many quotient triples occur. \(\square\)

Arithmetic conjugacy is used here solely to identify lattices with tensors. It is not identified with conjugacy by holomorphic automorphisms of \(Y\).

There are finitely many quotient Hodge pairs as well: \(h^{1,1}(X)=\operatorname{rank}\Lambda^F\) and
\[
2(h^{1,1}(X)-h^{2,1}(X))=e(Y)/m.
\]
This observation also works when \(e(Y)=0\).

## Complete rank-one quotient reduction

**Corollary.** If the simply connected covering threefolds occupy finitely many deformation classes, then all their strict Calabi–Yau free quotients with \(\rho(X)=1\) form an algebraically bounded collection. In particular they have finitely many deformation classes in the input's exact sense.

**Proof.** Since \(\operatorname{Pic}(X)\simeq H^2(X,\mathbb Z)\), choose a line bundle \(A\) lifting the primitive generator of the free part with positive cubic. It is ample: an existing ample line bundle has free class \(k[A]\), for some positive integer \(k\), so \(A\) is numerically a positive multiple of an ample class. Torsion does not affect ampleness.

The preceding proposition gives finitely many possibilities for
\[
d=A^3>0,\qquad c=c_2(X)\cdot A.
\]
Therefore
\[
\chi(X,A^{\otimes k})=\frac d6k^3+\frac c{12}k
\]
ranges over finitely many Hilbert polynomials. The uniform theorem that \(10A\) is very ample gives finitely many Hilbert schemes containing all these quotients. This is [Oguiso–Peternell, *On polarized canonical Calabi–Yau threefolds*, Theorem I(3)](https://doi.org/10.1007/BF01446628), in the formulation already used and sourced in [the numerical route](numerical-route.md).

The smooth strict Calabi–Yau locus and its finite stratification into smooth connected quasi-projective bases give the allowed smooth projective families; the precise locus argument is recorded in that same note. Thus boundedness supplies the required deformation finiteness. \(\square\)

The rank-one condition belongs to the quotient, not the cover. This conclusion is therefore stronger than treating only rank-one simply connected covers.

## What a bounded source family additionally gives

Suppose the covers are represented by finitely many smooth projective families over finite-type bases, with relative ample bundles. This is stronger than merely having finitely many unpolarized deformation classes.

After finite stratification and taking a sufficiently high power, each family has a complete relative projective embedding. Its polarized automorphisms are the projective stabilizer of that embedded family. These stabilizers form a finite-type scheme over the parameter base. Moreover,
\[
H^0(Y,T_Y)\simeq H^0(Y,\Omega_Y^2)=0,
\]
using contraction with the holomorphic volume form. Hence their fibers are finite. A quasi-finite morphism of finite type has uniformly bounded fiber lengths on a quasi-compact base; see [Stacks, Lemma 29.58.9](https://stacks.math.columbia.edu/tag/03JA).

The kernel of the action on \(H^2(Y,\mathbb Z)\) preserves the chosen relative polarization on each fiber. Combining its bounded stabilizer order with the congruence bound for the cohomological image yields a uniform bound for **all** finite subgroups of \(\operatorname{Aut}(Y)\) in the source family, whether or not their actions are free. The stabilizer morphism need not be proper or finite over the base; quasi-finiteness and finite type are sufficient here.

For comparison, [Prokhorov–Shramov, *Jordan property for groups of birational selfmaps*, Theorem 1.8(i)](https://arxiv.org/abs/1307.1784) bounds finite subgroup orders in \(\operatorname{Bir}(Y)\) for each fixed non-uniruled \(Y\) with \(q(Y)=0\). An order bound by itself does not count conjugacy classes or quotient deformation types.

### A polarized action family

For a fixed finite group \(G\), actions preserving the chosen covering polarization form a finite-type parameter space. Indeed, put one projective stabilizer variable for every element of \(G\) and impose the finitely many multiplication equations. Freeness is an open condition: remove the proper images of the fixed loci of all nonidentity elements. Preservation of the holomorphic three-form is imposed on the induced action on the line bundle of relative volume forms.

The universal free quotient exists over this locus and is smooth. It is projective because the norm of the covering polarization has a canonical permutation linearization and descends to a relatively ample bundle. Stratifying the parameter locus produces finitely many smooth projective quotient families. A group-order bound leaves only finitely many abstract groups.

Thus a bounded source family plus a uniform supply of invariant covering polarizations in finitely many polarized bounded families would prove boundedness of all the corresponding quotients. For rank-one covering fibers the given polarization is automatically invariant, so this construction captures every action. For general rank, that automatic invariance fails.

## The remaining equivariant obstruction

A finite group can always be made to preserve an ample class by averaging, but the size of the resulting polarization has not been controlled.

For a chosen ample line bundle \(H\) on \(Y\), its norm
\[
B=\bigotimes_{g\in G}g^*H
\]
has a canonical \(G\)-linearization. It descends to an ample line bundle \(A\) on \(X=Y/G\). If \(m=|G|\), then
\[
q^*A=B,\qquad
c_2(X)\cdot A
=\frac1m c_2(Y)\cdot\sum_{g\in G}g^*H
=c_2(Y)\cdot H.
\]
Thus a bounded polarized source family gives a bounded \(c_2\)-degree for these norm polarizations on the quotients. However,
\[
A^3=\frac1m\left(\sum_{g\in G}g^*H\right)^3,
\]
and the mixed intersections in this cubic are not bounded by the group order and \(H^3\) alone. Likewise, the degree of an automorphism graph in the product embedding is \((H+g^*H)^3\). Bounded automorphism order does not give the graph-degree bound needed to choose finitely many Hilbert components.

The arithmetic argument cannot repair this by replacing its conjugating matrices with geometric automorphisms. The image of \(\operatorname{Aut}(Y)\) in \(\Gamma\) need not have been shown to have finite index, and finite-subgroup conjugacy finiteness is not inherited by arbitrary subgroups. A concrete group-theoretic warning is [Grunewald–Platonov, *On finite extensions of arithmetic groups*](https://doi.org/10.1016/S0764-4442(97)83545-8): they construct a finitely generated subgroup of \(\mathrm{GL}_4(\mathbb Z)\) with infinitely many conjugacy classes of subgroups of order four. This is an obstruction to that group-theoretic inference, not an example of Calabi–Yau quotients violating finiteness.

Cone geometry can supply missing information in other settings. For example, [Cattaneo–Fu, *Finiteness of Klein actions and real structures on compact hyperkähler manifolds*, Theorem 1.4 and §7](https://arxiv.org/abs/1806.03864) proves finite-subgroup conjugacy finiteness there using the cone conjecture. That theorem concerns hyperkähler manifolds and is not applicable to strict Calabi–Yau threefolds. A theorem about one fixed source would also need a family-uniform argument before giving the quotient-family conclusion sought here.

## Remaining target

The continuation [quotient-family.md](quotient-family.md) proves finite quotient diffeomorphism types in every rank and extends the deformation-finiteness conclusion to quotient Picard rank two. The remaining complex deformation issue is therefore rank at least three under the covering-finiteness hypothesis. The stronger algebraic boundedness conclusion in arbitrary rank is still unproved.

Assuming finitely many simply connected deformation classes and incorporating that continuation, a failure of the desired deformation-finiteness reduction can only remain among quotients of Picard rank at least three, with bounded finite fundamental-group order and a finite list of smooth manifolds and cubic and \(c_2\) forms.

A sufficient additional theorem would bound the volume of some ample integral class on one representative of each quotient deformation class in that finite numerical list, or provide finitely many global equivariant families meeting all actions. The rank-one argument here gives the stronger algebraic boundedness result in rank one. The continuation establishes deformation finiteness in rank two. Neither the Euler-characteristic order bound, birational finite-group boundedness, nor numerical arithmetic conjugacy supplies the higher-rank complex conclusion.
