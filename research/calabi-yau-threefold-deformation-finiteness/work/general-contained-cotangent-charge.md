# Cotangent restriction at a charged contained flop

Date: 2026-10-27. Status: an intrinsic surface formula for the ancestral component charge, a logarithmic surface criterion that pays every previous contained contribution to that component, and an exact surface interpretation of an adverse ordinary contained step. A short actual toric history shows that ancestry alone does not make every component charge nonnegative. That history is outside the selected canonical first-wall setting, and its relatively anti-nef weighted charges remain positive. The deductions await independent mathematical review. The general selected-first-wall weighted inequality remains unproved.

## The surface charge

Retain the scalar-source comparison and the full transformed old-plane boundary from [coalescence compensation](general-scalar-coalescence-compensation.md). On each smooth model write

\[
E=\sum_iE_i,\qquad
\mathcal F_E=\left(\Omega_X^1+\mathcal O_X\frac{df}{f}\right)^{**},
\qquad
\mathcal W=
\left(\operatorname{Sym}^3\mathcal F_E\otimes\mathcal O_X(-E)\right)^{**},
\qquad J=-\operatorname{ch}_2(\mathcal W).
\tag{CT1}
\]

The sheaf \(\mathcal W\) is the unique reflexive transform of the actual rank-ten bundle on the original scalar resolution. The equality follows from the canonical identification in codimension one; it is not a fresh choice of a logarithmic bundle at each step. Its determinant is trivial and

\[
J=15\left(c_2(\mathcal F_E)-\frac13c_1(\mathcal F_E)^2\right).
\tag{CT2}
\]

Let \(S=E_i\) be a smooth proper transformed prime, and assume that the full reduced boundary is simple normal crossings on a neighborhood of \(S\). Set

\[
D=(E-S)|_S.
\]

Thus \(D\) is the reduced SNC intersection boundary on the surface, not an independently chosen divisor. Then its exact component charge is

\[
\boxed{
b_S:=JS
=15\,e(S\setminus D)-5(K_S+D)^2.
}
\tag{CT3}
\]

Indeed, logarithmic residue along \(S\) gives the vector-bundle extension

\[
0\longrightarrow\Omega_S^1(\log D)
\longrightarrow\mathcal F_E|_S
\longrightarrow\mathcal O_S\longrightarrow0.
\tag{CT4}
\]

Its first Chern class is \(K_S+D\), while its second Chern number is the logarithmic Euler number \(e(S\setminus D)\). Substitution in (CT2) proves (CT3). This argument uses only a proper surface inside the smooth threefold, so it also applies to a threefold projective over an affine base.

There are two immediate component certificates.

* If a positive multiple of \(K_S+D\) is effective, logarithmic Bogomolov–Miyaoka–Yau gives \((K_S+D)^2\le3e(S\setminus D)\), hence \(b_S\ge0\). This is [Langer, *Logarithmic orbifold Euler numbers of surfaces with applications*, Theorem 0.1](https://arxiv.org/pdf/math/0012180#page=2), specialized to the smooth reduced SNC pair. Nefness of \(K_S+D\) is not required.
* If \(D=0\), scalar ancestry makes \(S\) rational. Consequently \(c_2(S)+K_S^2=12\) and \(K_S^2\le9\), giving
  \[
  \boxed{b_S=180-20K_S^2\ge0.}
  \tag{CT5}
  \]

Combining either certificate with the actual history identity gives

\[
\sum_{E_{i,j}C_j<0}\kappa_j(-E_{i,j}C_j)
\le
\sum_{E_{i,j}C_j\ge0}\kappa_jE_{i,j}C_j.
\tag{CT6}
\]

Thus the favorable contributions in the completed comparison pay the entire adverse contribution to this component. The history producing the final surface need not consist of ordinary flops or preserve normal crossings. Only the final surface criterion is used in (CT6). An analogous bound at an intermediate prefix requires the criterion on that intermediate surface; no chronological bound for every separate step is asserted.

In particular, a negative final row on a smooth SNC transformed plane requires both a nonempty intersection boundary and

\[
\kappa(S,K_S+D)=-\infty.
\tag{CT7}
\]

This identifies a remaining logarithmic surface problem. Scalar ancestry does not itself make (CT7) impossible.

Consequently, an isolated adjacent target has movable orbifold Chern nonnegativity if it has a smooth crepant model with full SNC exceptional boundary on which every component satisfies one of the two certificates above. All component rows are then nonnegative, and the [component compensation identity](general-scalar-coalescence-compensation.md#from-the-component-certificate-to-positivity) applies. This sufficient condition concerns the actual exceptional surface pairs and requires no prescribed singularity presentation.

## An adverse ordinary step is a surface blow-down

Consider an ordinary flop with old curve \(C\simeq\mathbb P^1\). Suppose \(C\subset S\), that \(S\) is smooth near \(C\), and that

\[
SC<0.
\]

Put \(a=C_S^2\). The normal sequence and adjunction give

\[
0\longrightarrow\mathcal O_C(a)
\longrightarrow\mathcal O_C(-1)^{\oplus2}
\longrightarrow\mathcal O_C(-2-a)\longrightarrow0,
\qquad SC=-2-a.
\tag{CT8}
\]

The injection forces \(a\le-1\), and the strict negativity forces \(a=-1\). Therefore

\[
\boxed{C_S^2=SC=-1.}
\tag{CT9}
\]

The strict transform \(S^+\) is smooth near the image point, and the induced map

\[
\pi:S\longrightarrow S^+
\tag{CT10}
\]

is the contraction of this surface \((-1)\)-curve. This follows directly from the two rulings of the exceptional quadric in the common ordinary-flop blow-up. The row changes by

\[
b_S-b_{S^+}=\kappa,
\tag{CT11}
\]

where \(\kappa\) is the rank-ten charge, normalized by the actual old curve \(C\).

Suppose the relevant surface pairs are SNC on both sides. Write

\[
D=\varepsilon C+D_0,
\qquad \varepsilon\in\{0,1\},
\qquad d=D_0C,
\qquad D^+=\pi_*D_0,
\tag{CT12}
\]

and assume that the \(d\) contacts are transverse and distinct. The branches through the image point are distinct; in the SNC case \(d\le2\). Here \(\varepsilon=1\) means that another boundary component contains the old flopping curve.

The actual logarithmic surface transformation is

\[
K_S+D=\pi^*(K_{S^+}+D^+)
+(1+\varepsilon-d)C.
\tag{CT13}
\]

The complements agree off the exceptional curve and its image. The old contribution is \((1-\varepsilon)(2-d)\), while the image point belongs to the new complement exactly when \(d=0\). Thus

\[
e(S\setminus D)-e(S^+\setminus D^+)
=(1-\varepsilon)(2-d)-\mathbf1_{d=0}.
\tag{CT14}
\]

Equations (CT3), (CT13) and (CT14) give the exact contained debit

\[
\boxed{
\kappa
=15\left((1-\varepsilon)(2-d)-\mathbf1_{d=0}\right)
+5(1+\varepsilon-d)^2.
}
\tag{CT15}
\]

| Containment in the surface boundary | \(d=0\) | \(d=1\) | \(d=2\) |
|---|---:|---:|---:|
| \(\varepsilon=0\) | \(20\) | \(15\) | \(5\) |
| \(\varepsilon=1\) | \(5\) | \(5\) | \(0\) |

This is the component restriction explanation of the corresponding [ordinary SNC charges](general-snc-contact-compensation.md). A contained flop is generally charged. The incidence with the rest of the full boundary changes the debit, so counting surface blow-ups and blow-downs without the boundary loses the charge.

## The restriction that prevents trivial descent

The simplest contained step already shows why the initial trivialization does not persist. Suppose \(S\) is the only boundary near \(C\). Restricting (CT4) to \(C\) first gives

\[
\Omega_S^1|_C\simeq\mathcal O_C(1)\oplus\mathcal O_C(-2).
\]

The residue extension has class \(c_1(N_{S/X})\), whose degree on \(C\) is \(K_SC=-1\). Its \(H^1(\mathcal O_C(-2))\) component is therefore nonzero. The nontrivial extension of \(\mathcal O_C\) by \(\mathcal O_C(-2)\) is \(\mathcal O_C(-1)^{\oplus2}\). Hence

\[
\boxed{
\mathcal F_E|_C
\simeq\mathcal O_C(1)\oplus\mathcal O_C(-1)^{\oplus2}.
}
\tag{CT16}
\]

Because \(EC=-1\), taking the normalized symmetric cube gives

\[
\boxed{
\mathcal W|_C
\simeq
\mathcal O_C(-2)^{\oplus4}
\oplus\mathcal O_C^{\oplus3}
\oplus\mathcal O_C(2)^{\oplus2}
\oplus\mathcal O_C(4).
}
\tag{CT17}
\]

This bundle cannot descend through the contraction of \(C\). Its charge is \(20\), as (CT15) predicts. The source ancestor was trivial on its original plane, but earlier steps have changed its lattice along the transformed surface.

For the existing [scalar-to-node-modulo-involution first wall](general-scalar-flop-nonquotient-example.md), the smooth exceptional quadric has a single boundary component and therefore

\[
b_{\mathbb P^1\times\mathbb P^1}=180-20\cdot8=20.
\tag{CT18}
\]

The standard surface relation
\(\operatorname{Bl}_{p,q}\mathbb P^2\to\mathbb P^1\times\mathbb P^1\)
contracts the strict line through two distinct points. In an ordinary realization with only this boundary, the two transverse point contacts contribute \(20+20\), and the contained contraction contributes \(-20\). The remaining component charge is exactly (CT18). This calculation pays a necessary contained step; it does not try to remove that step from the comparison.

## The actual surface-sheaf charge

The surface blow-down description also retains isolated nonfree defects. For (CT10), set

\[
B=\mathcal W|_S,\qquad V=\mathcal W^+|_{S^+},\qquad
\overline V=V^{**}.
\]

These restrictions are torsion-free: a reflexive sheaf on a smooth threefold is free outside finitely many points, and restriction by the smooth surface equation lowers depth by one without introducing a zero-dimensional torsion subsheaf. Their determinant is trivial. Near the contracted point put

\[
w=\ell(\overline V/\pi_*B),\qquad
h=\ell(R^1\pi_*B),\qquad
\ell_+=\ell(\overline V/V).
\tag{CT19}
\]

The identifications off the center imply \((\pi_*B)^{**}=\overline V\), so every term is a well-defined nonnegative length. The [surface Riemann–Roch calculation](general-reflexive-flop-discriminant.md#the-surface-discriminant-lemma), with determinant coefficient zero, gives

\[
\boxed{\kappa=w+h-\ell_+.}
\tag{CT20}
\]

If the target restriction is locally free, the debit is exactly its width plus height. Vanishing then forces \(B=\pi^*V\), and conversely such a pullback has zero debit. When the target restriction is not free, discarding its double-dual quotient would overstate the charge. The threefold transport theorem supplies \(w+h\ge\ell_+\).

There is a related formula for any smooth proper component \(S\), without SNC near it. Put \(A=\mathcal F_E|_S\). It is torsion-free, and the ambient codimension-two identity (CT2) gives

\[
\frac{b_S}{15}
=\deg\left(c_2(A^{**})-\frac13c_1(A^{**})^2\right)
+\ell(A^{**}/A).
\tag{CT21}
\]

The finite nonfree correction has favorable sign. The remaining vector bundle \(A^{**}\), however, retains its actual codimension-one logarithmic boundary data. Its discriminant has no automatic sign merely because \(S\) is rational.

For a nonnormal transformed component, passing to its normalization also introduces conductor data along curves. Equations (CT3) and (CT21) do not discard that data or assert a sign for it. The zero-history argument propagated triviality by canonical pullback isomorphisms on a common resolution. A charged step replaces those isomorphisms by the nonzero modification measured in (CT20), so the same normalization descent argument cannot be applied unchanged.

## A negative row in an actual scalar-plane history

Here is a single local construction showing that the separate component budget does not follow from ancestry alone. It is projective over an affine toric base, not a compact Calabi–Yau example and not a selected canonical first wall.

Use the height-one rays whose two-dimensional coordinates are

\[
\begin{array}{c|rrrrrrrrr}
 &o&a&b&c&d&e&f&g&h\\\hline
x&0&1&0&-1&1&-1&0&2&0\\
y&0&0&1&-1&1&0&-1&0&2.
\end{array}
\tag{CT22}
\]

The initial maximal cones, with strings denoting their three rays, are

\[
ode,\ oef,\ ofd,\ adf,\ adg,\ agf,
\ bde,\ bdh,\ bhe,\ cef.
\tag{CT23}
\]

All are unimodular. The three compact divisors of rays \(o,a,b\) are disjoint planes. Contracting their stars gives the four cones
\(def,dfg,deh,cef\), whose indices are \(3,3,3,1\). The first three are scalar \(\frac13(1,1,1)\) cones: their interior ray is the average of their three primitive generators. Thus the initial sheaf in (CT1) is the actual scalar pullback bundle, trivial on all three planes.

Perform the six diagonal exchanges in the next table. Each uses a parallelogram relation, so every step is an ordinary flop. The listed component rows follow either from (CT3) or from (CT15) and its reverse.

| Step | Old and new diagonal | Rank-ten charge | \((b_o,b_a,b_b)\) |
|---|---|---:|---:|
| \(0\) | — | — | \((0,0,0)\) |
| \(1\) | \(df\to oa\) | \(5\) | \((5,5,0)\) |
| \(2\) | \(de\to ob\) | \(5\) | \((10,5,5)\) |
| \(3\) | \(ef\to oc\) | \(20\) | \((30,5,5)\) |
| \(4\) | \(od\to ab\) | \(5\) | \((25,10,10)\) |
| \(5\) | \(oe\to bc\) | \(15\) | \((10,10,25)\) |
| \(6\) | \(of\to ac\) | \(15\) | \((-5,25,25)\) |

For completeness, every fan in this specified order is regular. With the heights at \(c,e,f\) fixed to zero, strict lower-hull certificates \((h_o,h_a,h_b,h_d,h_g,h_h)\) are

\[
\begin{array}{c|rrrrrr}
0&1&4&4&4&9&9\\
1&1&3&5&5&6&11\\
2&1&4&4&6&8&8\\
3&-1&0&0&0&2&2\\
4&-1&0&0&2&3&3\\
5&-2&-1&-3&-1&2&-2\\
6&-3&-4&-4&-4&-3&-3.
\end{array}
\tag{CT24}
\]

For each triangle, its affine height is strictly less than the listed height of every other ray. These integer certificates prove projectivity over the affine cone and, together with the single diagonal exchange, give the projective elementary small contractions.

The final central divisor is again \(\mathbb P^2\), but its full intersection boundary consists of two distinct lines. Hence

\[
e(\mathbb P^2\setminus(L_1\cup L_2))=0,
\qquad (K_{\mathbb P^2}+L_1+L_2)^2=1,
\qquad b_o=-5.
\tag{CT25}
\]

The actual earlier central credits total \(30\), while its later contained debits total \(35\). Thus a universal rowwise bound of the form (CT6), without an additional surface or contraction hypothesis, is false even for smooth SNC scalar-plane histories.

The construction does not contradict the selected-wall problem. The common affine cone is the cone over the pentagon with vertices \(c,f,g,h,e\). Its boundary ray \(d\) is the midpoint of \(g,h\). The initial scalar model has

\[
\rho(Y_0/Z)=6-3=3,
\tag{CT26}
\]

and its divisor of ray \(d\) maps onto a curve of \(Z\). Thus \(Y_0\to Z\) is also divisorial, whereas the selected canonical wall is small and elementary. No target contracting precisely the three final compact primes to isolated points is asserted.

There is a sharper exclusion for the specified ordering. For \(E_a,E_b\), the product of their old curve degrees is zero at every step except \(od\to ab\), where it equals one. The [isolated-target relative incidence identity](general-contained-relative-history.md#first-incidence-forces-a-later-contained-operation) would therefore read \(\delta_4=0\), contradicting strict direction \(\delta_4>0\). This particular sequence cannot be the directed relative history to an isolated selected target, independently of its negative component row.

The weighted relative test is favorable in this same example. For
\(F=uE_o+vE_a+wE_b\ge0\), the toric wall inequalities on the final model give

\[
-F\text{ nef over }Z
\iff v=w=t,\qquad \frac{2t}{3}\le u\le t.
\tag{CT27}
\]

For example the walls \(ad,bd\) force \(v=w\), the walls \(ac,bc\) force \(u\le v,w\), and the central plane lines force \(3u\ge v+w\); the remaining wall inequalities add nothing. Consequently

\[
\boxed{JF=-5u+50t\ge45t\ge0.}
\tag{CT28}
\]

So the negative row is paid by the actual relative coefficient constraints. This separates the false unconditional component claim from the still relevant weighted contraction claim.

## The remaining mechanism

Restriction supplies an exact answer in the smooth SNC case: the component budget is the logarithmic surface expression (CT3), and an adverse ordinary step is the actual point-contraction modification (CT20). It supplies a whole-history upper bound when the final pair satisfies logarithmic BMY, or when the rational component has empty intersection boundary. It does not force a contained charge to vanish.

For a selected isolated scalar first target, the remaining task is to control the weighted sum

\[
\sum_i m_i\left(15e(E_i\setminus D_i)-5(K_{E_i}+D_i)^2\right)
\tag{CT29}
\]

on the actual relatively anti-nef coefficient cone, where this SNC formula is available, and to retain the surface sheaf and conductor corrections where it is not. A componentwise proof can restrict to nonempty boundaries of logarithmic Kodaira dimension minus infinity. The actual six-step calculation shows why one must also use the selected contraction or its coefficient constraints; initial triviality on the old planes and arbitrary smooth flop ancestry are insufficient by themselves.
