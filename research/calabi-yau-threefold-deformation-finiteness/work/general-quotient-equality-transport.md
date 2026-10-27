# Quotient equality and the information retained by cotangent transport

Date: 2026-10-27. Status: proved limits of the local tower, a compact zero-charge escape example, and a positive criterion for targets with a finite abelian cover. The ordinary quotient equality remainder is not resolved in general.

## Result

The [finite complete intersection cover theorem](general-cotangent-hull-compensation.md#result) constructs actual reflexive sheaves \(H_m\), for positive multiples \(m\) of three, with
\[
r_m=\binom{m+2}{2},
\qquad a_m=\binom{m+3}{4},
\qquad
a_m\bigl(c_Y(D)-\widehat c_2(T)\beta\bigr)
=-\operatorname{ch}_2(H_m)N+Q_m+R_m.
\tag{QE1}
\]
Here \(N=N_\sigma(f^*D)\) is the actual negative part on the prepared smooth model, \(Q_m\ge0\) is the directed smooth-flop charge, and \(R_m\ge0\) includes the full Du Val endpoint charge. Over a point with a smooth quotient cover, the functional \(\Gamma_{f,y}\) in that theorem is zero. Thus equality only gives a subquartic error estimate; it does not by itself make any fixed local charge zero.

This note proves four statements relevant to that remainder.

* On a fixed quotient neighborhood, the actual tower is a positive sum of finitely many fixed reflexive modules with total multiplicity \(O(m^2)\). Every additive charge whose entire support remains in that neighborhood is therefore \(O(m^2)\).
* No nontrivial algebraic representation of \(\mathrm{SL}_3\) can kill a non-scalar quotient group. Consequently, the scalar quotient trick of making a symmetric cotangent representation into a coarse vector bundle cannot be extended to all quotient groups by choosing a higher Schur functor with nonzero second Chern coefficient.
* A smooth projective Calabi–Yau resolution of \(E^3/\mu_3\) has projective flops along curves escaping its quotient exceptional divisor, while the actual normalized cover tower has exactly zero charge along every smooth flop.
* For any projective target admitting a finite surjective cover by an abelian variety, every pseudoeffective divisor class is nef. Thus the preceding example has \(N=0\) for every movable class on its quotient target. It does not disprove the desired equality implication for an actual positive negative part.

The distinction between a local quotient neighborhood and the whole neighborhood of an escaping curve is essential throughout.

## The actual tower on a quotient neighborhood

Let \(U=V/G\) be an isolated quotient germ, where \(V\) is a smooth three-dimensional germ and \(G\subset\mathrm{SL}(W)\), with \(W\) the three-dimensional cotangent representation. Use the smooth equivariant upper model in the cover construction:
\[
\widetilde f:Z\longrightarrow V,
\qquad p:Z\longrightarrow X_U.
\tag{QE2}
\]
After an equivariant analytic linearization of \(V\), its cotangent bundle is equivariantly trivial. Hence
\[
B=(\widetilde f^*\Omega_V^1)^{**}
=\mathcal O_Z\otimes W,
\qquad
A_m=\operatorname{Sym}^mB\otimes(\det B)^{-m/3}
=\mathcal O_Z\otimes\operatorname{Sym}^mW.
\tag{QE3}
\]
The last equality uses \(\det W=1\). It concerns this actual upper-model bundle, not the virtual cotangent complex or an unspecified reflexive pullback downstairs.

For each irreducible representation \(\rho\) of \(G\), define the fixed reflexive sheaf
\[
F_\rho=
\bigl((p_*\mathcal O_Z\otimes\rho)^G\bigr)^{**}.
\tag{QE4}
\]
Its rank is \(\dim\rho\): over the regular puncture the map is a \(G\)-torsor. If \(n_\rho(m)\) is the multiplicity of \(\rho\) in \(\operatorname{Sym}^mW\), exactness of invariants and compatibility of reflexive hull with finite direct sums give
\[
H_m|_{X_U}
=\bigoplus_\rho F_\rho^{\oplus n_\rho(m)},
\qquad
\sum_\rho n_\rho(m)\dim\rho=r_m.
\tag{QE5}
\]
Thus the finitely many summands are independent of \(m\), and their total multiplicity is at most \(r_m=O(m^2)\).

Let \(\ell\) be an additive numerical charge on these sheaves on fixed geometry. Examples include the raw second Chern character pairing, the smooth surface width-and-height charge, and the complete Du Val charge, including its representation trace term. Reflexive transform, direct image, higher direct image, and reflexive hull all preserve direct sums in the formulas at issue. Therefore
\[
\ell(H_m)=\sum_\rho n_\rho(m)\ell(F_\rho),
\qquad
|\ell(H_m)|
\le r_m\max_\rho\frac{|\ell(F_\rho)|}{\dim\rho}
=O(m^2).
\tag{QE6}
\]
The same assertion holds for a fixed finite sequence of such operations. No discriminant additivity is asserted or needed: (QE6) uses the additive raw second Chern character and the additive terms in the existing [smooth charge formula](general-reflexive-flop-compensation.md#the-complete-surface-charge) and [Du Val charge formula](general-canonical-escape-cost.md#a-nonnegative-charge-on-a-du-val-surface-resolution).

In particular, an estimate \(\ell(H_m)=O(m^3)\), or even \(O(m^2)\), places no vanishing condition on the fixed numbers \(\ell(F_\rho)\). Dividing by \(a_m\asymp m^4\) forgets every such fixed local charge.

This statement has a precise geometric restriction. The decomposition (QE5) is defined on \(X_U\). It applies to a flop or endpoint charge only when the full support needed to calculate that charge lies in a region carrying that decomposition. A selected escaping curve has a positive-dimensional image in \(Y\); its whole neighborhood need not lie in \(X_U\). The globally glued \(H_m\) need not split into the fixed \(F_\rho\) there. Consequently, (QE6) is not a proof that every global escaping-curve charge is quadratic. The compact example below addresses that different issue directly.

## Which representation the normalized tower sees

Put
\[
Z=G\cap\mu_3\subset\mathrm{SL}_3,
\tag{QE7}
\]
the subgroup acting by scalar matrices. For \(3\mid m\), every element of \(Z\) acts trivially on \(\operatorname{Sym}^mW\). Thus an irreducible representation with nontrivial \(Z\)-character never occurs in (QE5).

For the remaining representations, their leading multiplicity can be computed without a classification. If the eigenvalues of \(g\in G\) on \(W\) are \(\lambda_1,\lambda_2,\lambda_3\), then
\[
\sum_{m\ge0}
\operatorname{tr}_{\operatorname{Sym}^mW}(g)t^m
=\prod_{i=1}^3(1-\lambda_i t)^{-1}.
\tag{QE8}
\]
For a nonscalar \(g\), every pole has order at most two, so its coefficient is \(O(m)\). For a scalar \(g\in Z\) and \(3\mid m\), the trace equals \(r_m\). Character orthogonality therefore gives, for each irreducible \(\rho\) on which \(Z\) acts trivially,
\[
n_\rho(m)
=\frac{|Z|\dim\rho}{|G|}r_m+O(m).
\tag{QE9}
\]
All constants here depend only on the fixed finite group and representation.

Suppose a charge in (QE6) is nonnegative on every fixed summand. Then the stronger estimate
\[
\ell(H_m)=o(m^2)
\tag{QE10}
\]
would force \(\ell(F_\rho)=0\) for every \(\rho\) trivial on \(Z\), by (QE9). The existing subquartic equality estimate does not provide (QE10). It also cannot see representations with nontrivial central character at all.

For the scalar group \(G=\mu_3\), the tower with \(3\mid m\) consists only of the trivial representation. This loss of scalar monodromy is exact, not an asymptotic approximation.

## No higher Schur functor removes non-scalar monodromy

Let
\[
R:\mathrm{SL}_3\longrightarrow\mathrm{GL}(V_R)
\tag{QE11}
\]
be a nontrivial algebraic representation. Its kernel is contained in the center \(\mu_3\). Indeed, the Lie algebra of the kernel is an ideal in the simple Lie algebra \(\mathfrak{sl}_3\). It is either all of \(\mathfrak{sl}_3\), which would make the representation trivial because \(\mathrm{SL}_3\) is connected, or zero. In the latter case the kernel is a finite normal subgroup of a connected group, hence central.

It follows that
\[
G\not\subset\mu_3
\quad\Longrightarrow\quad
R|_G\text{ is nontrivial}
\tag{QE12}
\]
for every nontrivial \(R\). This applies to a Schur functor, a finite positive sum of Schur functors, and their plethysms whenever the resulting representation is nontrivial. A nonzero second Chern coefficient on \(\mathrm{SL}_3\)-bundles in particular excludes the trivial representation. Determinant normalization does not change (QE12), since the determinant is already trivial on \(\mathrm{SL}_3\).

The corresponding sheaf statement is also exact. For the isolated quotient map \(q:\mathbb C^3\to\mathbb C^3/G\), set
\[
M_R=(q_*(\mathcal O_{\mathbb C^3}\otimes V_R))^G.
\tag{QE13}
\]
Then
\[
M_R\text{ is locally free at the quotient point}
\quad\Longleftrightarrow\quad
R|_G\text{ is trivial}.
\tag{QE14}
\]
The reverse implication is immediate. For the forward implication, pull a hypothetical local free basis back to \(\mathbb C^3\). Its canonical \(G\)-linearization acts trivially on the fiber at the origin. On the puncture, where \(q\) is a torsor, this pullback is \(G\)-equivariantly isomorphic to \(\mathcal O\otimes V_R\). Both reflexive extensions across the origin are unique, so the isomorphism extends equivariantly. Their fibers at the origin would identify the trivial representation with \(V_R\), proving the implication.

Combining (QE12) and (QE14), no actual algebraic functor of the \(\mathrm{SL}_3\) cotangent representation with nonzero second Chern coefficient can make the coarse covariant sheaf locally free at a non-scalar quotient point. This obstructs extending the coarse vector-bundle descent step used in the [scalar wall argument](general-scalar-quotient-wall-charge.md#why-the-canonical-wall-charge-cannot-vanish) by merely choosing a larger symmetric or Schur power. It does not obstruct actual reflexive lattices on a resolution, nor constructions with additional geometry depending on the quotient group.

## A compact escaping flop with zero tower charge

Let \(E\) be an elliptic curve with multiplication by a primitive cube root \(\zeta\), and put
\[
A=E^3,
\qquad G=\langle(\zeta,\zeta,\zeta)\rangle,
\qquad Y=A/G.
\tag{QE15}
\]
The action has twenty-seven fixed points. Blow up those points and take the quotient:
\[
\beta:\widetilde A\longrightarrow A,
\qquad q:\widetilde A\longrightarrow X=\widetilde A/G,
\qquad f:X\longrightarrow Y.
\tag{QE16}
\]
The quotient \(X\) is smooth. Near an exceptional divisor, coordinates on the blowup may be chosen as
\[
(u,v,w)=(z_1,z_2/z_1,z_3/z_1),
\qquad
\zeta(u,v,w)=(\zeta u,v,w),
\qquad
q(u,v,w)=(u^3,v,w).
\tag{QE17}
\]
The invariant volume form becomes
\[
dz_1\wedge dz_2\wedge dz_3
=u^2du\wedge dv\wedge dw
=\tfrac13d(u^3)\wedge dv\wedge dw.
\tag{QE18}
\]
It descends without a zero or pole, so \(K_X\simeq\mathcal O_X\) and \(f\) is crepant. The exceptional components are twenty-seven disjoint planes with normal bundle \(\mathcal O_{\mathbb P^2}(-3)\). Blowup preserves \(H^i(\mathcal O)\), and the \(G\)-invariants in \(H^1(A,\mathcal O_A)\) and \(H^2(A,\mathcal O_A)\) vanish. Thus \(X\) is a smooth projective Calabi–Yau threefold with \(h^1(\mathcal O_X)=h^2(\mathcal O_X)=0\).

Use this global finite cover to make the same actual tower as in (QE3). The bundle \(B=\beta^*\Omega_A^1\) is trivial, with the scalar action of \(G\) on its three-dimensional space of constant forms. For \(3\mid m\), its normalized symmetric power has trivial \(G\)-action. Consequently
\[
A_m=\mathcal O_{\widetilde A}^{\oplus r_m}
\quad\text{equivariantly with trivial fiber action},
\qquad
H_m=(q_*A_m)^G=\mathcal O_X^{\oplus r_m}.
\tag{QE19}
\]
This is a global equality of actual sheaves with the required punctured cotangent identification. No passage from a virtual class is involved.

Under any smooth flop, the reflexive transform of \(\mathcal O_X^{\oplus r_m}\) is \(\mathcal O_{X'}^{\oplus r_m}\). Therefore its raw second Chern character charge, and hence the corresponding \(Q_m\), is exactly zero:
\[
Q_m=0
\qquad(3\mid m).
\tag{QE20}
\]

There are projective flops escaping the original exceptional support. Start with a coordinate elliptic curve
\[
\widetilde C_0=E\times\{p\}\times\{q\}\subset A,
\tag{QE21}
\]
where \(p,q\) are fixed by multiplication by \(\zeta\), and include the analogous curves in the other two directions. Each curve contains three fixed points. Its strict transform in \(\widetilde A\) maps to a rational curve \(C\subset X\), meeting three distinct exceptional planes transversely. The twenty-seven resulting curves are pairwise disjoint after the blowup: curves in different directions that used to meet separate at distinct tangent points of the exceptional plane.

Their normal bundles can be calculated directly. Write \(p_1,p_2,p_3\) for the fixed points on one coordinate elliptic curve. Blowing up those three points changes its initially trivial normal bundle to
\[
N_{\widetilde C/\widetilde A}
=\mathcal O_E(-p_1-p_2-p_3)^{\oplus2}.
\tag{QE22}
\]
The map \(q_C:\widetilde C\to C\simeq\mathbb P^1\) has degree three. In (QE17), the normal coordinates \(v,w\) are unchanged by the quotient, including at its branch points. Thus
\[
q_C^*N_{C/X}=N_{\widetilde C/\widetilde A}.
\tag{QE23}
\]
If \(N_{C/X}=\mathcal O(a)\oplus\mathcal O(b)\), its pullback is a sum of line bundles of degrees \(3a,3b\). The right side of (QE23) is a sum of two equal line bundles of degree \(-3\), hence semistable. It follows that \(a=b=-1\).

The existence of a projective simultaneous small contraction of these twenty-seven curves, with twenty-seven ordinary double points as its images, is established in [Filippini–Garbagnati, *A rigid Calabi–Yau 3-fold*, Proposition 3.3 and Section 5](https://arxiv.org/pdf/1102.1854#page=14). Its flop is therefore a projective smooth flop escaping the union of the original exceptional planes. Equation (QE20) applies to it.

The corresponding curve in the quotient stack is
\[
\mathcal C=[E/\mu_3],
\qquad
\deg K_{\mathcal C}=-2+3(1-1/3)=0.
\tag{QE24}
\]
It has three orbifold points of order three and an infinite orbifold fundamental group: the étale stack cover \(E\to\mathcal C\) identifies \(\pi_1(E)\simeq\mathbb Z^2\) with a subgroup of index three. Thus escaping a quotient exceptional divisor alone supplies neither a positive tower charge nor finiteness of the orbifold fundamental group of the image curve.

## A finite abelian cover already forces nefness

Let \(q:A\to Y\) be any finite surjective morphism from a projective abelian variety to a normal projective variety, and consider real Cartier divisor classes on \(Y\). Every effective divisor on \(A\) is nef. For an irreducible curve \(C\subset A\), translate an effective representative so that it does not contain \(C\). Translation preserves numerical equivalence, and intersection with that representative is nonnegative. Passing to limits proves
\[
\overline{\operatorname{Eff}}(A)=\operatorname{Nef}(A).
\tag{QE25}
\]
If \(D\) is pseudoeffective on \(Y\), then \(q^*D\) is pseudoeffective and hence nef on \(A\). Nefness descends under a finite surjective map: for a curve \(C\subset Y\), choose a curve \(C'\subset A\) mapping finitely onto it, and use
\[
(q^*D)C'=\deg(C'/C)\,DC.
\tag{QE26}
\]
Since every nef class is a limit of ample, hence movable, classes, this proves
\[
\overline{\operatorname{Eff}}(Y)
=\overline{\operatorname{Mov}}(Y)
=\operatorname{Nef}(Y).
\tag{QE27}
\]
In particular, no Chern equality hypothesis is needed for movable-to-nef on such a target.

There is also no nontrivial projective birational contraction of \(Y\). If \(h:Y\to Z\) were one, the pullback \(D=h^*H\) of an ample Cartier divisor on \(Z\) would be big and nef. Its pullback to \(A\) would be big and nef, hence ample: a nef line bundle on an abelian variety is described by a semipositive Hermitian form, and positive top self-intersection makes that form positive definite. Ampleness descends under a finite surjective map, so \(D\) would be ample, contradicting a positive-dimensional fiber of \(h\).

Apply (QE27) to \(Y=E^3/\mu_3\). Every movable \(D\) on this particular coarse target is nef, and for every resolution \(f\),
\[
N_\sigma(f^*D)=0.
\tag{QE28}
\]
The escaping flop in the preceding section therefore cannot be selected by a nonzero actual negative part of a movable class on that quotient target. In particular, it is not a canonical birational wall of \(Y\). The example rules out arguments based only on the existence of an escaping smooth flop and its local quotient ancestry; it leaves the actual-negative-part and common-base conditions intact.

## The isolated group is cyclic of odd order

There is a useful group reduction for the remaining ordinary quotient problem. An isolated Gorenstein quotient singularity in dimension three has a cyclic local quotient group, by [Kurano–Nishi, *Gorenstein isolated quotient singularities of odd prime dimension are cyclic*, Theorem 1.1 and Lemma 1.3](https://arxiv.org/pdf/0903.3270#page=2). In the present setting, no nonidentity element of \(G\subset\mathrm{SL}_3\) has eigenvalue one.

Its order is odd. Otherwise Cauchy's theorem would supply an involution. Its eigenvalues lie in \(\{1,-1\}\), and determinant one in odd dimension forces at least one eigenvalue to be one, contrary to isolatedness. Hence
\[
G\simeq\mu_r,
\qquad r\text{ odd}.
\tag{QE29}
\]
Every nontrivial stabilizer on a representable curve in the canonical stack is consequently of odd order at least three.

If an additional argument establishes that a selected stack curve has coarse space \(\mathbb P^1\), trivial generic stabilizer, and finite orbifold fundamental group, it can have at most two nontrivial orbifold points. Indeed, with three or more points of orders \(r_i\ge3\), its orbifold Euler characteristic satisfies
\[
\chi_{\mathrm{orb}}
=2-\sum_i(1-1/r_i)\le0,
\tag{QE30}
\]
and orbifold uniformization makes its fundamental group infinite. The finiteness premise is additional geometry; it does not follow from the quotient singularities or from escaping the exceptional support. Equation (QE24) is a compact counterexample to that unsupported inference.

## The exact quadratic budget at equality

There is a consequence for the global history that does not require any local decomposition along an escaping curve. Fix a rational history in (QE1), assume \(c_Y(D)=0\), and suppose the actual \(N\) is supported over ordinary quotient points. Write \(N=\sum_yN_y\), and use the actual fixed sheaves \(F_{y,\rho}\) in (QE4). Because the support of \(N_y\) lies in its quotient neighborhood, (QE5) and (QE9) give
\[
\operatorname{ch}_2(H_m)N
=r_m\mathcal B_f(N)+O(m),
\qquad
\mathcal B_f(N)
=\sum_y\frac{|Z_y|}{|G_y|}
\sum_{\rho|_{Z_y}=1}
(\dim\rho)\operatorname{ch}_2(F_{y,\rho})N_y.
\tag{QE31}
\]
All models, divisors, and lattices are fixed in this limit. The index \(\rho|_{Z_y}=1\) means that \(Z_y\) acts trivially on the entire representation.

Equation (QE1) now reads
\[
a_m\widehat c_2(T)\beta+Q_m+R_m
=r_m\mathcal B_f(N)+O(m).
\tag{QE32}
\]
The three terms on the left are nonnegative. Since \(a_m/r_m\) tends to infinity, first \(\widehat c_2(T)\beta=0\), and then
\[
Q_m+R_m=r_m\mathcal B_f(N)+O(m),
\qquad
\mathcal B_f(N)\ge0.
\tag{QE33}
\]
Thus ordinary quotient equality improves the general cubic error estimate to a definite quadratic budget on a fixed history. It does not make this budget zero. In particular, a positive fixed local charge of order \(m^2\) is compatible with (QE33).

For a scalar quotient, only the trivial representation occurs, and \(F_{\mathbf1}=\mathcal O_{X_U}\). To see the latter equality even when \(p\) is not finite, factor through the quotient \(Z/G\to X_U\); this is a proper birational map to the normal \(X_U\), so its direct image of the structure sheaf is \(\mathcal O_{X_U}\). If all points supporting \(N\) are scalar, then \(\operatorname{ch}_2(H_m)N=0\) exactly. Equation (QE32), before the asymptotic expansion, yields
\[
\widehat c_2(T)\beta=0,
\qquad Q_m=R_m=0
\quad(3\mid m).
\tag{QE34}
\]
Turning (QE34) into a contradiction to a selected escape still requires the geometric compatibility used by the scalar wall route. The compact example establishes that an arbitrary escaping smooth flop alone cannot provide that contradiction.

## Remaining input

The local representation calculation and the global compact example leave distinct issues. Formula (QE6) explains why a subquartic bound on fixed quotient-neighborhood charges cannot prove strictness, while (QE33) identifies the remaining quadratic budget on an actual equality history. Equations (QE19)–(QE24) show that even an actual global escaping flop can have zero normalized cotangent charge. Formula (QE28) explains exactly why that example does not satisfy the actual positive-negative-part condition relevant to (QE1).

A proof of the unresolved quotient equality implication must therefore use information connecting the selected escape to \(N_\sigma(f^*D)>0\) and to its common canonical base, or obtain a stronger estimate on the actual globally glued lattice. Any endpoint comparison must retain the Du Val charge in \(R_m\). This note proves neither strictness for every such selected escape nor equality-implies-nef for all ordinary quotient targets, and it supplies no counterexample to either statement.
