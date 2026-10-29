# Odd cohomology of a Picard-one Fano fourfold

Author: Lacia. Date: 2026-10-28. Status: a primary-source counterexample to universal rational third-cohomology vanishing, followed by direct numerical deductions for a hypothetical smooth Tonoli cap. The imported preprint result and the new deductions await independent review.

## Result

A smooth projective Fano fourfold of Picard number one can have nonzero rational \(H^3\). Thus Picard rank alone cannot remove the positive-\(b_3\) branch of the smooth-cap problem.

For a hypothetical smooth cap of the retained degree-seventeen exact deformation class, the numerical restrictions below give

\[
1\le q=h^{2,1}(W)\le23,\qquad
q-2s\le10,\qquad q-s\le16,
\qquad s=h^{3,1}(W),
\tag{O1}
\]

and force failure of anticanonical normal generation already in degree two. These are necessary conditions; they do not exclude every cap with positive \(b_3\).

## The primary rank-one counterexample

[Frassineti, *Prime Fano fourfolds in classical and generalized Grassmannians*, Theorem 1.1 and Proposition 5.3, pp. 12–13](https://arxiv.org/pdf/2609.09310v1#page=12), constructs

\[
W_{\rm ex}=Z(s)\subset\operatorname{OGr}(2,7),
\qquad
s\in H^0\bigl(\operatorname{OGr}(2,7),
\operatorname{Sym}^2\mathcal S\bigr)
\quad\text{general}.
\tag{O2}
\]

Here \(\mathcal S\) is the rank-two **spinor** bundle, not the tautological bundle. Global generation supplies a smooth four-dimensional general zero locus. Its invariants are

\[
\rho(W_{\rm ex})=1,\qquad -K_{W_{\rm ex}}\text{ primitive},\qquad
(-K_{W_{\rm ex}})^4=72,
\]
\[
h^{2,1}=3,\qquad h^{3,1}=0,\qquad h^{2,2}=8.
\tag{O3}
\]

Koszul cohomology and the cotangent sequence give \(h^j(\Omega^1)=(0,1,3,0)\), hence \(b_3=6\). No blowup increases the Picard number.

This is the September 8, 2026 preprint, with no listed journal reference. No Hodge or Jacobian identification from Section 5.1 is imported. The volume \(72\) does not meet the cap volume \(17\).

## Integral torsion is a separate issue

[Ottem–Rennemo, *Fano varieties with torsion in the third cohomology group*, Theorem 1.1 and Proposition 4.2](https://arxiv.org/html/2309.10793v2#S4.SS2), gives another smooth Picard-one Fano fourfold with

\[
H^3(W,\mathbf Z)\simeq\mathbf Z/2.
\tag{O4}
\]

Its rational \(H^3\) is zero. Thus it disproves integral vanishing but does not supply the positive \(h^{2,1}\) needed in (O1). The construction (O2) supplies that distinct rational-cohomology counterexample.

No conclusion about the torsion in (O2) is used. The cap calculation below concerns rational Hodge numbers and integral Chern numbers.

## The general Hodge restriction

Let \(W\) be any smooth projective Fano fourfold with \(\rho(W)=1\), and put

\[
A=-K_W,\qquad
q=h^{2,1}(W),\qquad s=h^{3,1}(W),\qquad t=h^{2,2}(W).
\]

Kodaira vanishing and Hodge symmetry give \(h^{p,0}=0\) for \(p>0\) and \(h^{1,1}=1\). Hence

\[
b_1=b_7=0,\qquad b_3=b_5=2q,
\qquad b_4=t+2s,
\qquad e(W)=4+t+2s-4q.
\tag{O5}
\]

In particular, all rational odd cohomology is governed by \(q\). Hard Lefschetz makes

\[
Q_A(\alpha,\beta)=\int_W A\alpha\beta
\tag{O6}
\]

a nondegenerate alternating polarization on \(H^3(W,\mathbf Q)\). Its Hodge types are only \((2,1)\) and \((1,2)\); after a Tate twist this is a polarizable weight-one Hodge structure. The corresponding intermediate Jacobian is therefore an abelian variety of dimension \(q\). None of these general facts forces \(q=0\).

There is also a geometric support restriction. Rational connectedness of a Fano manifold gives coniveau at least one in positive cohomological degree; for a smooth proper variety, rational coniveau equals rational strong coniveau. The precise interfaces are [Benoist–Ottem, *Two coniveau filtrations*, Theorem 2.1, the description preceding it, and Section 7.2](https://www.math.ens.psl.eu/~benoist/articles/Coniveau.pdf). Consequently finitely many resolutions of prime divisors supply a surjection

\[
\bigoplus_i H^1(\widetilde D_i,\mathbf Q)(-1)
\twoheadrightarrow H^3(W,\mathbf Q).
\tag{O7}
\]

If \(q>0\), at least one such \(\widetilde D_i\) has positive irregularity. Since \(\rho(W)=1\), every effective prime divisor \(D_i\) is ample. A normal \(D_i\) with rational singularities would instead satisfy

\[
H^1(\widetilde D_i,\mathcal O_{\widetilde D_i})
=H^1(D_i,\mathcal O_{D_i})=0.
\tag{O8}
\]

Indeed, the divisor sequence reduces the latter group to \(H^2(W,\mathcal O_W(-D_i))\), which vanishes by Serre duality and Kodaira vanishing for \(K_W+D_i\). Thus a divisor supporting the nonzero rational \(H^3\) must include a component with irregular resolution; such a component is nonnormal or has nonrational singularities. This explains why replacing the support divisor by a smooth ample member would lose the odd cohomology. It provides no uniform numerical bound for \(q\).

## The retained cap input

Let \(X\) be a member of the exact deformation class treated in [the class-level cap exclusion](primitive-cap-deformation-class.md#class-level-exclusion). Under a hypothetical smooth Fano cap \(X\in|A|\), retain

\[
\operatorname{Pic}(W)=\mathbf Z[A],\qquad
A=-K_W,\qquad
A^4=17,\qquad c_2(W)A^2=50,
\qquad
(h^{1,1}(X),h^{2,1}(X))=(1,23).
\tag{O9}
\]

The earlier exclusion of all smooth caps with \(b_3(W)=0\) is an inherited input, not reproved here. Its later [canonical-cap extension](canonical-cap-index-topology.md#transport-to-the-exact-tonoli-deformation-class) treats a larger class of ambient singularities; the present calculation only uses smooth \(W\).

The prime volume \(17\) itself forces Fano index one: if \(A=rB\) in the integral Picard group, then \(r^4\) divides \(17\), so \(r=1\). A theorem requiring index greater than one cannot apply to this branch.

Adjunction on the smooth anticanonical divisor gives

\[
c_2(X)=c_2(W)|_X,\qquad
c_3(X)=\bigl(c_3(W)-Ac_2(W)\bigr)|_X.
\]

Since \(e(X)=2(1-23)=-44\), it follows that

\[
\boxed{Ac_3(W)=6.}
\tag{O10}
\]

The weak Lefschetz injection

\[
H^3(W,\mathbf Q)\hookrightarrow H^3(X,\mathbf Q)
\tag{O11}
\]

is a map of Hodge structures. Therefore \(q\le23\), while the retained zero-\(b_3\) exclusion gives \(q\ge1\).

More precisely, the image in (O11) is a rational level-one sub-Hodge structure, nondegenerate for the cup-product pairing on \(X\): that pairing restricts to (O6). A hypothetical cap thus imposes an abelian part in the degree-three Hodge structure of its actual boundary representative. This is a restriction on that representative, not an exclusion of every representative of the exact deformation class.

## Direct Riemann–Roch calculation

Write the integrated Chern numbers as

\[
d=c_1^4,\qquad x=c_1^2c_2,\qquad
y=c_2^2,\qquad z=c_1c_3,\qquad e=c_4.
\]

Hirzebruch–Riemann–Roch gives

\[
\begin{aligned}
720\chi(\mathcal O_W)&=-d+4x+3y+z-e,\\
180\chi(\Omega^1_W)&=-d+4x+3y-14z-31e,\\
180\chi(T_W)&=29d-71x+3y+76z-31e.
\end{aligned}
\tag{O12}
\]

For clarity, these are direct universal polynomial calculations. Use

\[
\begin{aligned}
\operatorname{ch}(T_W)
={}&4+c_1+\frac{c_1^2-2c_2}{2}
+\frac{c_1^3-3c_1c_2+3c_3}{6}\\
&+\frac{c_1^4-4c_1^2c_2+2c_2^2+4c_1c_3-4c_4}{24},
\end{aligned}
\]

reverse the odd Chern-character terms for \(\Omega^1_W\), and multiply by the Todd class with

\[
\operatorname{td}_1=\frac{c_1}{2},\quad
\operatorname{td}_2=\frac{c_1^2+c_2}{12},\quad
\operatorname{td}_3=\frac{c_1c_2}{24},\quad
720\operatorname{td}_4=-c_1^4+4c_1^2c_2+3c_2^2+c_1c_3-c_4.
\]

Equivalently,

\[
\chi(\Omega^1_W)=4\chi(\mathcal O_W)-\frac z{12}-\frac e6,
\qquad
\chi(T_W)-\chi(\Omega^1_W)=\frac{2d-5x+6z}{12}.
\tag{O13}
\]

For the Fano fourfold,

\[
\chi(\mathcal O_W)=1,\qquad
\chi(\Omega^1_W)=-1+q-s.
\]

Substituting \((d,x,z)=(17,50,6)\) and (O5) yields

\[
\boxed{
\begin{aligned}
c_2(W)^2&=186+2s-2q,\\
h^{2,2}(W)&=23+4s-2q,\\
e(W)&=27+6s-6q,\\
\chi(T_W)&=q-s-16.
\end{aligned}}
\tag{O14}
\]

No positivity of the topological Euler characteristic is assumed.

## Positivity and the Hodge-number bound

The classes \(A^2\) and \(c_2(W)\) are linearly independent in \(H^{2,2}(W,\mathbf Q)\). Otherwise \(A^2c_2=50\) and \(A^4=17\) would imply

\[
c_2(W)=\frac{50}{17}A^2,
\qquad
c_2(W)^2=\frac{2500}{17},
\]

contradicting integrality of the Chern number. Hence \(t\ge2\). Formula (O14) makes \(t\) odd, so in fact

\[
\boxed{t\ge3,\qquad q-2s\le10.}
\tag{O15}
\]

With \(q\le23\),

\[
2(q-s)=q+(q-2s)\le33,
\]

and therefore

\[
\boxed{q-s\le16,\qquad c_2(W)^2\ge154,\qquad \chi(T_W)\le0.}
\tag{O16}
\]

The middle Hodge–Riemann form is positive definite on \(H^{2,2}(W,\mathbf R)\) here: its primitive part is positive, and the remaining Lefschetz summand is generated by \(A^2\), because \(h^{1,1}=1\). The independent pair consequently also satisfies

\[
17\,c_2(W)^2-2500
=662+34(s-q)>0.
\tag{O17}
\]

This gives the weaker inequality \(q-s\le19\); it is compatible with (O16).

Kodaira–Akizuki–Nakano vanishing, applied to \(T_W\simeq\Omega_W^3\otimes A\), gives \(H^i(W,T_W)=0\) for \(i\ge2\). Hence

\[
h^1(T_W)-h^0(T_W)=16+s-q\ge0.
\tag{O18}
\]

There is also \(h^0(T_W)\le7\). Indeed \(H^0(T_W(-A))=H^0(\Omega_W^3)=0\), while the tangent-normal sequence on \(X\), together with \(H^0(T_X)=0\), injects the restricted vector fields into \(H^0(X,A|_X)\), of dimension seven. These deformation dimensions do not force \(q=0\).

The numerical choice \(q=1,s=0\), for example, gives

\[
(c_2^2,h^{2,2},e,\chi(T_W))=(184,21,21,-15)
\]

and satisfies all the displayed restrictions. This is a consistency check on necessary equations, not a geometric realization.

## Failure of anticanonical normal generation

For any smooth Fano fourfold, direct Riemann–Roch and Kodaira vanishing give

\[
h^0(W,mA)
=1+\frac{d\,m^2(m+1)^2+x\,m(m+1)}{24}
\qquad(m\ge0).
\tag{O19}
\]

Thus the hypothetical cap in (O9) has

\[
h^0(A)=8,\qquad h^0(2A)=39,\qquad h^0(3A)=128.
\tag{O20}
\]

In particular,

\[
\dim\operatorname{Sym}^2H^0(A)=36<39=h^0(2A).
\]

The quadratic multiplication map has cokernel of dimension at least three. Therefore

\[
\boxed{\bigoplus_{m\ge0}H^0(W,mA)
\text{ is not generated in degree one}.}
\tag{O21}
\]

Every hypothetical smooth cap needs at least three independent degree-two generators modulo products of linear sections. A cap with normally generated anticanonical bundle is excluded regardless of its \(b_3\). This does not imply that \(A\) is not very ample: an embedding by a complete linear system can fail projective normality. No general normal-generation theorem is assumed for all smooth Picard-one Fano fourfolds.

## Remaining scope

The proposed universal rational \(H^3\)-vanishing shortcut fails because of the actual primary example (O2). The distinction from integral torsion and from constructions that increase Picard number is essential.

At volume \(17\), the present argument retains a positive-\(b_3\), index-one possibility subject to (O1), (O14)–(O18), the Hodge-substructure condition (O11), and the unavoidable quadratic-generation defect (O21). No smooth cap with these invariants has been constructed, and none has been excluded in full generality here.

The result does not reopen the frozen Tonoli cone computation or the already established zero-\(b_3\) class-level exclusion. It supplies a precise negative answer to the general vanishing test and identifies additional necessary conditions on the remaining smooth-cap branch. No conclusion about unrestricted Calabi–Yau deformation finiteness follows.
