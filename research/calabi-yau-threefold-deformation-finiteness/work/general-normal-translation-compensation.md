# Normal translation and complete ordinary compensation

Date: 2026-10-25. Status: compensation for every ordinary flop whose center is not contained in the reduced divisor, including arbitrary contacts with its old residue cycle. A local translation pays the complete old residue debt by specialization. The resulting enlarged mixed-history theorem retains the initial-SNC equality-to-nef conclusion. A separate automatic extension statement applies to compact exceptional divisors with vanishing higher structure-sheaf cohomology. These deductions await independent mathematical review. Contained centers meeting noncentral residue and unrestricted nonordinary histories remain unresolved; no unrestricted deformation-finiteness theorem is claimed.

Continuation: [contained contact on the normal cone](general-contained-contact-compensation.md) proves compensation for every one-sided support case by reversal, and for arbitrary reduced homogeneous normal-cone divisors with both centers contained. Its rank-two logarithmic bundle estimate permits arbitrary singularities on the exceptional quadric. An actual SNC grid has zero cost, so this extension does not supply a new equality-to-nef theorem; higher normal-order terms remain unresolved.

## Result

Let \(X\dashrightarrow X^+\) be an ordinary Atiyah flop of smooth Calabi–Yau threefolds, with curves \(C,C^+\). Let \(E\) be any reduced divisor such that \(C\not\subset E\). Use
\[
\Theta_E=c_2(X)+\frac23E^2-[Z_E],
\qquad
Z_E=[\mathcal G_E^{**}/\mathcal G_E]_2,
\qquad
\mathcal G_E=\Omega_X^1+\mathcal O_X\frac{df}{f}.
\tag{NT1}
\]
For a directed divisor class \(P\), put
\[
k=EC\ge0,
\qquad PC=-\delta<0,
\qquad P^+C^+=\delta.
\tag{NT2}
\]
Then
\[
\boxed{\Theta_EP\ge\Theta_{E^+}P^+.}
\tag{NT3}
\]
There is no assumption on the singularities of \(E\), on its normalization, on transverse analytic isotriviality, or on the contact of \(Z_E\) with \(C\).

More precisely, let \(z_0\) be the coefficient of \(C^+\) in \(Z_{E^+}\). On the common blow-up \(W\), with exceptional quadric \(Q\), define
\[
m_C(Z_E)=Q\widetilde Z_E,
\tag{NT4}
\]
where \(\widetilde Z_E\) is the strict transform. The translation constructed below gives integers \(z_\eta,v\ge0\) such that
\[
\boxed{z_0=z_\eta+m_C(Z_E)+v,}
\tag{NT5}
\]
\[
z_\eta\ge\frac23k^2-2\qquad(k\ge2).
\tag{NT6}
\]
Here \(z_\eta\) is the new central residue coefficient for a general translated divisor, and \(v\) is the coefficient of an effective Jacobian specialization defect. Thus
\[
\kappa_0:=2-\frac23k^2+z_0-m_C(Z_E)
=\left(2-\frac23k^2+z_\eta\right)+v\ge0.
\tag{NT7}
\]
The cases \(k=0,1\) have costs \(2\delta\) and \(4\delta/3\), respectively. General residue contact does not by itself imply that the cost is strictly positive.

This removes the compatible-product restriction from the ordinary noncontaining-center result in the [transverse residue note](general-transverse-residue-transport.md). The argument is entirely local in the analytic ordinary-flop germ. It does not require that the auxiliary divisor family extend to the compact projective threefold.

## The exact debt to be paid

Let \(p:W\to X\), \(q:W\to X^+\) be the common blow-up. The [exact residue transport formula](general-transverse-residue-transport.md#the-old-residue-debt) gives
\[
q^*P^+=p^*P-\delta Q,
\qquad
P^+Z_{E^+}-PZ_E=\delta\bigl(z_0-m_C(Z_E)\bigr).
\]
Combined with the ordinary Chern and cubic changes, this yields
\[
\Theta_EP-\Theta_{E^+}P^+
=\delta\left(2-\frac23k^2+z_0-m_C(Z_E)\right).
\tag{NT8}
\]
For an irreducible residue curve \(\Gamma\ne C\), the number \(m_C(\Gamma)\) is the total order of the ideal of \(C\) pulled back to the normalization of \(\Gamma\). Thus (NT4) includes singular and tangential curve contacts. Since \(C\not\subset E\), no component of \(Z_E\) equals \(C\).

The task is to pay the term \(m_C(Z_E)\), rather than discard it. Formula (NT5) does so before any numerical estimate is applied.

## A monic equation near the whole center

Use the standard neighborhood of the zero section
\[
C\subset\operatorname{Tot}\bigl(\mathcal O_{\mathbb P^1}(-1)^{\oplus2}\bigr).
\]
Choose the point \(t=\infty\) outside the finite set \(E\cap C\). On the affine chart use coordinates \((t,x,y)\), with \(C=\{x=y=0\}\). Choose disjoint small \(t\)-discs around all points of \(E\cap C\). After shrinking the normal bidisc, the divisor in their union is finite over \((x,y)\), and its total degree is \(k=EC\).

Weierstrass preparation in those discs, followed by multiplication of the resulting monic polynomials, represents the divisor near the center by
\[
f(t,x,y)=t^k+a_1(x,y)t^{k-1}+\cdots+a_k(x,y).
\tag{NT9}
\]
All roots remain in the chosen discs after shrinking. Outside those discs the original divisor and this equation are both empty near \(C\). Thus this is a representation of the divisor near the entire center, not just at one contact point. Multiplication by the preparation units does not change the absolute Jacobian ideal modulo \(f\).

The extension at infinity is explicit. With
\[
r=1/t,\qquad x_\infty=tx,\qquad y_\infty=ty,
\]
the corresponding section of \(\mathcal O(k)\) is
\[
r^k f(1/r,rx_\infty,ry_\infty)
=1+\sum_{i=1}^k r^i a_i(rx_\infty,ry_\infty).
\tag{NT10}
\]
It is holomorphic and equals one on \(r=0\). The monic preparation therefore produces a genuine analytic Cartier divisor near all of \(C\). The case \(k=0\) means the divisor misses the center and can be treated separately.

## Translation of the divisor

Choose constants \((a,b)\) generically and define
\[
f_\epsilon(t,x,y)=f(t,x-a\epsilon,y-b\epsilon).
\tag{NT11}
\]
These are again monic polynomials of degree \(k\). At infinity their equations are
\[
1+\sum_{i=1}^k r^i
a_i(rx_\infty-a\epsilon,ry_\infty-b\epsilon),
\tag{NT12}
\]
so they form a relative Cartier family on a neighborhood of the whole zero section and miss \(C\) at infinity.

On the finite chart, the family is an ambient translation of the original divisor. Hence it is reduced, and its full relative Jacobian quotient is flat in \(\epsilon\). In particular, the old residue cycles are translates of the old cycle; there is no old-side specialization defect near the center.

Because \(f\) is reduced and monic, its discriminant as a polynomial in \(t\) is not identically zero. Choose \((a,b)\) so that the line \((-a\epsilon,-b\epsilon)\) is not contained in that discriminant. For general sufficiently small nonzero \(\epsilon\),
\[
f_\epsilon(t,0,0)
\]
has \(k\) distinct roots. Therefore \(E_\epsilon\) is smooth along \(C\), meets it transversely, and its residue cycle misses \(C\).

On the flopped chart, with
\[
u=x,\qquad v=tx,\qquad s=y/x,
\]
the transformed equation is
\[
F_\epsilon(u,v,s)
=u^k f(v/u,u-a\epsilon,su-b\epsilon).
\tag{NT13}
\]
It is monic of degree \(k\) in \(v\), so it is a relative Cartier equation. Its fibers are the reduced strict transforms: away from \(u=0\) this follows from the old reduced equation, and the monic term \(v^k\) excludes an additional divisor supported on \(u=0\). The corresponding charts glue across \(C^+\).

The residue coefficient at the generic point of \(C^+\) is always computed from the **absolute** threefold Jacobian:
\[
z_\epsilon=
\operatorname{length}
\frac{\mathbb C(s)[[u,v]]}
{(F_\epsilon,\partial_uF_\epsilon,
\partial_vF_\epsilon,\partial_sF_\epsilon)}.
\tag{NT14}
\]
The translation does not replace this length by a relative plane-curve Tjurina number. On the general translated fiber the old residue cycle misses the center, so the already proved [absolute jet estimate](general-log-discriminant-compensation.md#the-absolute-residue-cost-of-an-ordinary-flop) applies and gives (NT6). Its leading degree-\(k\) binary form is independent of \(s\), as required there.

## Specialization of an old residue branch

Consider one normalization branch of an old residue curve at a point of \(C\), parameterized by
\[
z\longmapsto\bigl(t(z),x(z),y(z)\bigr).
\]
Put
\[
m=\min\{\operatorname{ord}_z x(z),
\operatorname{ord}_z y(z)\}.
\tag{NT15}
\]
This is its contribution to \(m_C(\Gamma)\). The translated branch has normal coordinates
\[
x(z)+a\epsilon,\qquad y(z)+b\epsilon.
\]
Choose the translation direction to avoid the finitely many branch directions as well as the discriminant condition above. The ideal generated by these two functions in \(\mathbb C\{z,\epsilon\}\) then has an isolated common zero and is a regular sequence.

Its blow-up, equivalently the closure of the graph of the normal direction, is the hypersurface
\[
\lambda\bigl(y(z)+b\epsilon\bigr)
-\mu\bigl(x(z)+a\epsilon\bigr)=0
\quad\text{in}\quad
\{(z,\epsilon)\}\times\mathbb P^1_{[\lambda:\mu]}.
\tag{NT16}
\]
Write \(x=z^m\widetilde x\), \(y=z^m\widetilde y\), with at least one of \(\widetilde x(0),\widetilde y(0)\) nonzero. At \(\epsilon=0\), equation (NT16) becomes
\[
z^m\bigl(\lambda\widetilde y(z)
-\mu\widetilde x(z)\bigr)=0.
\tag{NT17}
\]
As a special-fiber cycle, it is the strict transform of the original branch plus \(m\) copies of the exceptional \(\mathbb P^1\). Under the other blow-down, that exceptional curve maps isomorphically to \(C^+\): its old base point is fixed and its normal direction parametrizes the new center.

Summing over normalization branches, contact points and the multiplicities in \(Z_E\) proves the exact cycle identity
\[
\operatorname{sp}\bigl(Z_{E_\eta}^{\mathrm{str}}\bigr)
=Z_E^{\mathrm{str}}+m_C(Z_E)[C^+]
\tag{NT18}
\]
near \(C^+\). Here \(\eta\) denotes a general translated fiber. The computation is local and coefficientwise; it does not use global conservation of an intersection number.

## The effective new Jacobian correction

Apply the [Jacobian specialization construction](general-transverse-residue-transport.md#specialization-of-the-residue-cycle) to (NT13). Namely, take the quotient by \(F_\epsilon\) and all three ambient derivatives, remove its \(\epsilon\)-power torsion, and specialize its flat quotient. This gives
\[
Z_{E_0^+}=\operatorname{sp}(Z_{E_\eta^+})+V^+,
\qquad V^+\ge0.
\tag{NT19}
\]
For clarity, this is an exact consequence of
\[
0\longrightarrow\mathcal T/\epsilon\mathcal T
\longrightarrow\mathcal M_0
\longrightarrow(\mathcal M/\mathcal T)_0
\longrightarrow0,
\]
where \(\mathcal M\) is the full relative Jacobian quotient and \(\mathcal M/\mathcal T\) is flat over the parameter disc. It makes no assertion that formation of the reflexive hull commutes with specialization.

On the general fiber,
\[
Z_{E_\eta^+}=Z_{E_\eta}^{\mathrm{str}}+z_\eta[C^+].
\]
Combine this with (NT18)–(NT19) and compare coefficients of \(C^+\). Writing \(v\) for its coefficient in \(V^+\), one obtains exactly (NT5). Equations (NT6)–(NT8) prove (NT3).

This explains why the old debt cannot be dropped from the transport formula, but can nonetheless be paid. It reappears as an effective exceptional component of the flat limit of the translated old residue cycle. The remaining specialization correction has the favorable sign.

If \(\kappa_0=0\), then the translated general cost and \(v\) both vanish. Integrality gives \(3\mid k\); the cases \(k=0,1,2\) have strictly positive cost. Therefore every zero-cost step in this theorem has \(k\ge3\) and creates a new residue component with
\[
z_0=m_C(Z_E)+\frac23k^2-2>0,
\qquad P^+C^+=\delta>0.
\tag{NT20}
\]
No strictness claim for arbitrary old residue contact is needed for this conclusion.

## An enlarged complete-history theorem

Use the exact rational negative-part setup and common endpoint from the [shared compensation construction](general-log-discriminant-compensation.md#a-complete-conditional-compensation-theorem). Let
\[
L=P_0+N_0,\qquad L|_{\operatorname{Supp}N_0}\equiv0,
\qquad N_0\Theta_{E_0}\ge0,
\]
and suppose a finite directed ordinary-flop history makes the positive part nef. Allow each step to satisfy either of the following:

* The center is not contained in the current reduced support. Its contact with the old residue cycle is unrestricted, by (NT3).
* The center is contained in the support, and every noncentral residue component misses it. The [central-residue theorem](general-central-residue-compensation.md) applies.

Then the common endpoint identity gives
\[
\boxed{
c_2(X)L
=N_0\Theta_{E_0}
+\Theta_{E_{Z'}}g^*\beta
+\sum_j\delta_j\kappa_j\ge0.
}
\tag{NT21}
\]
All terms on the right are nonnegative.

If the initial support is SNC, equality in (NT21) implies that the directed history is empty, so \(P_0\) was already nef. Here is the additional argument needed to allow the new noncentral contacts.

Assume a nonempty history has total cost zero. At its first step, an SNC divisor has multiplicity at most two along a contained center. The central-residue theorem makes every such directed step strictly positive. Hence a zero-cost history must have a noncontaining step. Choose its **last** noncontaining step. By (NT20), it creates a residue curve with strictly positive degree against the transformed positive part.

Every subsequent step is contained and avoids noncentral residue components. It therefore cannot meet this curve unless its center equals that curve; equality is also impossible, because a directed center has negative degree and the curve has positive degree. The residue curve persists, with unchanged positive degree, to the nef model. The appended \(P\)-trivial smooth flops also preserve it and its positive degree, since they cannot contract a curve of positive \(P\)-degree.

At the common contraction endpoint the surviving curve lies in the full exceptional support. Its positive degree forces its image to be a singular curve \(B\subset T\) with \(\beta B>0\). The endpoint formula
\[
\Theta_{E_{Z'}}g^*\beta
=\widehat c_2(T)\beta
+\sum_B\left(\frac23-\frac1{|G_B|}\right)\beta B
\]
is then strictly positive, contradicting equality in (NT21). This last-creation argument allows earlier positive residue curves to be met by noncontaining steps; it does not assume they remain fixed throughout the entire history.

Consequently, for initial SNC support and the stated nonnegative weighted logarithmic defect,
\[
\boxed{c_2(X)L=0\quad\Longrightarrow\quad P_0\text{ is nef}}
\tag{NT22}
\]
within this enlarged class of complete histories. As before, numerical triviality of \(L\) on the fixed support then also makes \(L\) nef.

## Automatic persistence of a compact exceptional divisor

There is a separate way in which the actual exceptional geometry improves the divisor-family problem for nonordinary flops. Let \(U\) be a smooth threefold with trivial canonical bundle near a connected compact reduced Cartier divisor \(E\), and assume
\[
H^1(E,\mathcal O_E)=H^2(E,\mathcal O_E)=0.
\tag{NT23}
\]
Then every smooth holomorphic deformation of a neighborhood containing all of \(E\) carries a unique nearby deformation of \(E\) as an effective Cartier divisor. No relative generation of \(\mathcal O(E)\) is required.

Adjunction and Serre duality give
\[
N_{E/U}\simeq\omega_E,
\qquad H^0(N_{E/U})=H^1(N_{E/U})=0.
\]
For a disc family \(\mathcal U\to\Delta\), the compact embedding \(E\subset\mathcal U\) is a local complete intersection and its normal sequence is
\[
0\longrightarrow N_{E/U}
\longrightarrow N_{E/\mathcal U}
\longrightarrow\mathcal O_E\longrightarrow0.
\tag{NT24}
\]
Thus \(H^0(N_{E/\mathcal U})\simeq\mathbb C\) and \(H^1(N_{E/\mathcal U})=0\). The [Douady smoothness criterion of Buchweitz–Flenner, Proposition 5.2.5 and Example 5.2.7(1)](https://grk1670.math.uni-hamburg.de/moduli2013/BuchweitzFlenner-Defotheory.pdf#page=112) makes the local Douady space a smooth curve. Nearby compact subspaces still have \(h^0(\mathcal O)=1\), so their maps to the disc are constant. The induced map from the Douady curve to the disc has differential equal to the isomorphism from (NT24). The analytic inverse function theorem gives the unique actual family; relative Cartierness is open near the compact central divisor.

For the full reduced SNC exceptional divisor of a good crepant resolution of an isolated rational Gorenstein singularity, (NT23) is the vanishing stated in [Friedman–Laza, Theorem 2.5](https://epiga.episciences.org/14673/pdf#page=8). The [reduced-fiber result of Mauri–Shinder, Lemma 2.5 and the following discussion](https://arxiv.org/pdf/2212.06786#page=4), also permits a reduced Du Bois exceptional fiber. These hypotheses on the full fiber are not consequences asserted for every common endpoint here.

If \(E=\bigcup E_i\) is SNC and each component also has \(H^1(E_i,\mathcal O_{E_i})=0\), then \(H^2(E_i,\mathcal O_{E_i})=0\): restrict the union exact sequence and use that the intersection boundary has dimension at most one. The same argument extends every component uniquely. Their sum is the unique extension of \(E\), and smoothness and transversality persist near the compact central union. Hence this extension is relative SNC and its full Jacobian quotient is flat, locally given by the fixed ideals \((x,y)\) or \((xy,xz,yz)\). Its old specialization defect is zero.

If such a whole-neighborhood deformation also admits a simultaneous flop, the new Jacobian defect is exceptional, because the two families agree away from the exceptional loci. The [specialization identity](general-transverse-residue-transport.md#transport-through-a-simultaneous-flop-family) then transfers any established ordinary-fiber monotonicity to the central flop without requiring the old residue cycle itself to be exceptional.

The whole-neighborhood assumption remains essential. A deformation direction given only on a smaller neighborhood \(V\) of a flopping curve must lie in
\[
\operatorname{im}\bigl[H^1(U,T_U)\longrightarrow H^1(V,T_V)\bigr]
\tag{NT25}
\]
to extend to a neighborhood of all of \(E\). The localization sequence places the first-order obstruction in \(H^2_{U\setminus V}(U,T_U)\). Normal-sheaf vanishing for \(E\) does not remove that ambient extension obstruction. Nor does total persistence imply preservation of crossings when component irregularity is nonzero; [Friedman–Laza, Theorem 2.6(ii),(v)](https://epiga.episciences.org/14673/pdf#page=8) identifies the available crossing-smoothing directions through the groups \(H^1(E_i,\omega_{E_i})\).

## Remaining case

The general old-residue debt is now paid for every ordinary center not contained in the support. The remaining ordinary local case has a center contained in the support that also meets another residue component. Normal translation does not automatically treat it: the divisor then contains the entire zero section and need not admit the monic degree-\(EC\) presentation used in (NT9).

The automatic exceptional-divisor theorem removes separate line-bundle and section-lifting hypotheses when a deformation of the whole compact neighborhood is available. It does not construct that ambient deformation, and it does not establish all required boundary singularity or component-cohomology hypotheses on arbitrary intermediate models. These are still limitations of the general canonical selector.
