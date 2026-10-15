# Low-degree anticanonical filtration escape

This note closes the degree-at-most-four branch of the single point-prime endpoint under an explicit relative-nef hypothesis. The exceptional surface need not be normal. The bridge is its anticanonical section ring, obtained as the associated graded ring of a divisorial filtration on the threefold singularity.

The new result is conditional on the geometric hypotheses below. In particular, it neither produces a globally accessible relative-nef endpoint nor disposes of a nonnormal degree-five endpoint. The proof is recorded as a research result pending separate mathematical review.

## Statement

Work over \(\mathbb C\). Let

\[
f:X\longrightarrow Y
\]

be a projective crepant birational contraction from a smooth projective Calabi–Yau threefold, with \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\). Suppose:

1. The only exceptional prime is an integral divisor \(E\), and \(f(E)=p\) is a point.
2. Set-theoretically \(f^{-1}(p)=E\). Away from \(p\), the exceptional locus consists of finitely many pairwise disjoint ordinary \((-1,-1)\)-curves \(C_1,\ldots,C_N\), disjoint from \(E\), mapping to distinct ordinary double points. There are no other singularities of \(Y\).
3. The Cartier divisor \(-E\) is \(f\)-nef.
4. The integer \(d=E^3\) satisfies \(1\le d\le4\).

Then \(X\) admits an actual projective extremal transition. More precisely, one of the following occurs.

- The relative anticanonical small contraction constructed below has a nonordinary exceptional configuration or a dependent nodal configuration. The nodal-coloop theorem then supplies a smoothable projective small factor.
- That small contraction has only independent ordinary nodes. In this case \((Y,p)\) is an isolated canonical complete intersection. After deleting precisely the nodal coloops relative to the curve space of \(E\), a projective factor
  \[
  X\longrightarrow Y'\longrightarrow Y
  \]
  still contracts all of \(E\) to a point and has a projective smoothing.

No primitivity assumption is imposed on \(f\), and no normality assumption is imposed on \(E\). The first alternative uses the established small-contraction result of [the nodal-coloop note](nodal-coloop-flop-obstruction.md). The second alternative is proved here.

The disjoint-fibre assumption is explicit. If the whole fibre over \(p\) has only the one divisorial component \(E\), relative nefness already rules out a curve outside \(E\) meeting \(E\): such a curve has \(E\cdot C>0\), contradicting \(-E\cdot C\ge0\). Connectedness then rules out an attached external curve. This observation does not replace the other hypotheses on the remaining exceptional locus.

## Anticanonical model

Adjunction, valid for an integral Cartier divisor in a smooth threefold, gives

\[
\omega_E\simeq\mathcal O_E(E),\qquad
(-K_E)^2=d.
\tag{1}
\]

The surface is Gorenstein even when it is nonnormal. Its anticanonical line bundle is nef and big.

Relative base point freeness for the smooth threefold gives a factorization

\[
X\xrightarrow{q} Z\xrightarrow{g}Y
\tag{2}
\]

defined by sufficiently divisible multiples of \(-E\) over \(Y\). Here \(q\) contracts exactly the \(f\)-contracted curves on which \(E\) has degree zero. It does not contract \(E\), since \((-K_E)^2>0\), and it cannot contract any other divisor. Thus \(q\) is small. The construction is projective; adding a sufficiently ample pullback from \(Y\) realizes it by a global semiample divisor.

The target of a small crepant contraction from a smooth threefold has isolated Gorenstein terminal singularities. If the exceptional configuration of \(q\) is not a collection of independent ordinary nodes, the established small-factor result already gives the first alternative. For the rest of the proof, assume it is such a collection.

### Cartier descent

For every curve \(L\) contracted by \(q\), one has \(E\cdot L=0\). At an ordinary node, a line bundle on a small resolution descends as a line bundle exactly when its degree on the exceptional \(\mathbb P^1\) is zero.

One way to verify the needed direction is to use the formal neighbourhood of the exceptional curve. Its conormal bundle is \(\mathcal O(1)^{\oplus2}\), and its successive infinitesimal layers are

\[
\operatorname{Sym}^n\bigl(\mathcal O(1)^{\oplus2}\bigr)
   \simeq \mathcal O(n)^{\oplus(n+1)}.
\]

Their \(H^1\) and \(H^2\) vanish. Restriction therefore identifies the formal Picard group with \(\operatorname{Pic}(\mathbb P^1)\). A degree-zero line bundle is formally trivial; formal functions and faithful flatness of completion show that its direct image is invertible at the node and that pullback recovers the original bundle. Equivalently, the local node class group is \(\mathbb Z\), detected by this degree.

Apply this to \(\mathcal O_X(E)\). Its canonical section descends, and hence

\[
E=q^*\bar E
\tag{3}
\]

for an effective Cartier divisor \(\bar E\) on \(Z\). The divisor \(\bar E\) is integral: it is generically reduced and irreducible, and the Cartier quotient in the Cohen–Macaulay nodal threefold has no embedded component.

Since \(K_Z\) is trivial, adjunction gives

\[
\omega_{\bar E}\simeq\mathcal O_{\bar E}(\bar E).
\]

The descended line bundle \(-\bar E\) is relatively ample over \(Y\); its restriction to \(\bar E\), which maps to \(p\), is ample. Thus \(\bar E\) is an integral Gorenstein del Pezzo surface of degree \(d\).

Rationality of the nodes gives \(Rq_*\mathcal O_X=\mathcal O_Z\). The projection formula applied to (3) and to

\[
0\longrightarrow\mathcal O_X(-E)
 \longrightarrow\mathcal O_X
 \longrightarrow\mathcal O_E
 \longrightarrow0
\]

gives \(Rq_*\mathcal O_E=\mathcal O_{\bar E}\). Consequently

\[
R(E,-K_E)\simeq R(\bar E,-K_{\bar E})
\tag{4}
\]

as graded rings, including multiplication. In particular, passing to the anticanonical model has not replaced the ring by a proper Veronese subring.

## Divisorial filtration

Shrink \(Y\) to an affine neighbourhood of \(p\) avoiding the other nodes and put

\[
A=\mathcal O_{Y,p},\qquad
I_n=f_*\mathcal O_X(-nE)_p,\quad n\ge0.
\]

For \(n>0\), the divisor \(-nE\) is relatively nef and relatively big. Relative bigness here uses that \(f\) is birational. Relative Kawamata–Viehweg vanishing gives

\[
R^if_*\mathcal O_X(-nE)=0\quad(i>0,n>0).
\tag{5}
\]

For \(n=0\), the same vanishing follows from rationality of the canonical singularity \(Y\). Push forward the exact sequence

\[
0\longrightarrow\mathcal O_X(-(n+1)E)
 \longrightarrow\mathcal O_X(-nE)
 \longrightarrow\mathcal O_E(-nK_E)
 \longrightarrow0.
\]

It follows, for all \(n\ge0\), that

\[
I_n/I_{n+1}\simeq H^0(E,-nK_E),
\qquad
H^i(E,-nK_E)=0\quad(i>0).
\tag{6}
\]

These identifications respect products. Since \(E\) is integral and proper, \(H^0(E,\mathcal O_E)=\mathbb C\), and the \(n=0\) sequence also gives \(I_1=\mathfrak m_A\). Therefore

\[
\operatorname{gr}_I A
 \simeq R(E,-K_E)
 \simeq R(\bar E,-K_{\bar E}).
\tag{7}
\]

In particular, \(\chi(\mathcal O_E)=1\) follows in this setup and need not be added as a separate assumption.

The filtration is suitable for completion. Relative semiampleness implies finite generation of the Rees algebra \(\bigoplus I_n t^n\). If homogeneous generators have degrees at most \(c\), all their positive-degree coefficients belong to \(I_1=\mathfrak m_A\), so

\[
\mathfrak m_A^n\subseteq I_n
 \subseteq \mathfrak m_A^{\lceil n/c\rceil}.
\tag{8}
\]

Thus the \(I\)-adic and maximal-ideal topologies are equivalent.

## Complete-intersection lift

The anticanonical ring of an integral Gorenstein del Pezzo surface of degree at most four has the following presentation:

| Degree | Generator weight | Relation degree |
| --- | --- | --- |
| \(1\) | \(1,1,2,3\) | \(6\) |
| \(2\) | \(1,1,1,2\) | \(4\) |
| \(3\) | \(1,1,1,1\) | \(3\) |
| \(4\) | \(1,1,1,1,1\) | \(2,2\) |

For nonnormal surfaces this is stated explicitly in [Reid, §0.5](https://arxiv.org/pdf/alg-geom/9404002#page=2), with the embedding and vanishing argument in Corollary 4.10. Characteristic zero supplies the tame hypothesis. The same low-degree presentations, including the normal case, are given in [Grinenko, Proposition 3.1](https://www.mathnet.ru/links/35682d2444c0de4170bfeb5d73025c8e/rm1722_eng.pdf), printed page 262. Only the four displayed presentations are used here; no high-degree classification claim is needed.

For clarity, the fact needed is the presentation of the full section ring, rather than merely an abstract weighted projective model. In the displayed anticanonical presentations, the complete-intersection coordinate ring is Cohen–Macaulay of dimension three. Its degree-zero and degree-one local cohomology at the irrelevant ideal vanish, so it equals the full section ring. This also applies to the two weighted presentations.

Here is the elementary lifting argument. Write the ring in (7) as

\[
\mathbb C[x_1,\ldots,x_e]/(F_1,\ldots,F_a),
\]

where the variables carry the table's positive weights and the homogeneous \(F_i\) form a regular sequence. Lift the variables to elements of \(I_{\deg x_i}\). Completeness and (8) give a strict surjection

\[
\mathbb C[[x_1,\ldots,x_e]]
 \longrightarrow \widehat A.
\]

For each relation \(F_i\), its value on the lifts has filtration order higher than \(\deg F_i\). Subtract a lift of this higher initial term and repeat. The resulting convergent series \(\widetilde F_i\) lies in the kernel and has weighted initial form \(F_i\). Successively eliminating the initial term of any kernel element shows that the \(\widetilde F_i\) generate the kernel. Their initial forms are a regular sequence, so the lifted sequence is regular as well. Equivalently, its number is its height in the regular power-series ring.

Hence

\[
\widehat{\mathcal O}_{Y,p}
 \simeq
\mathbb C[[x_1,\ldots,x_e]]
 /(\widetilde F_1,\ldots,\widetilde F_a)
\tag{9}
\]

is a complete intersection. Being a local complete intersection descends from completion. This proves the claimed local bridge without assuming that \(E\), or \(\bar E\), is normal.

The point \(p\) is not an ordinary node: the crepant exceptional divisor \(E\) is a discrepancy-zero valuation, whereas a threefold ordinary node is terminal.

## Global smoothing and node deletion

It remains necessary to treat the old nodes. Local complete-intersection smoothability alone would not suffice.

Let \(V_E\subset N_1(X)_\mathbb Q\) be the span of classes of curves contained in \(E\). Call \(C_j\) a nodal coloop relative to \(E\) when

\[
[C_j]\notin
V_E+\operatorname{span}_{\mathbb Q}
 \{[C_i]:i\ne j\}.
\tag{10}
\]

Delete all such nodes from the contraction by the usual projective partial-resolution construction: choose a rational divisor functional zero on \(V_E\) and on all retained nodal classes, and positive on the deleted classes. The coloop classes are independent modulo the remaining span, so this functional exists. It is relatively nef. Relative base point freeness, followed by an ample pullback from \(Y\), gives \(X\to Y'\to Y\). This contracts precisely \(E\) and the retained nodes. Locally at \(p\), \(Y'\to Y\) is an isomorphism, so (9) remains valid.

For completeness, the relation between (10) and the global node deformation coordinates does not require \(E\) to be smooth.

In the support diagram used in [Gross, Theorem 3.8 and diagram (3.9)](https://arxiv.org/pdf/alg-geom/9506022#page=28), the dual of the obstruction map is restriction

\[
H^1(X,\Omega_X^1)
\longrightarrow
(R^1f_*\Omega_X^1)_p\oplus\mathbb C^N.
\tag{11}
\]

The summand at an ordinary node is one-dimensional; restriction of a divisor class to it is its intersection with the exceptional curve. The source is \(\operatorname{Pic}(X)\otimes\mathbb C\).

For restrictions of these divisor classes, the \(p\)-component of (11) is zero exactly when the divisor is numerically trivial on \(E\). One direction follows from the injectivity of the local Picard Chern-class map into the surface restriction used in Gross's proof. For the converse, (6) implies \(H^1(E,\mathcal O_E)=0\), and also

\[
H^1(E,\mathcal O_E(-nK_E))
=H^2(E,\mathcal O_E(-nK_E))=0
\quad(n\ge1).
\]

The successive infinitesimal Picard restriction sequences therefore identify the formal Picard group along \(E\) with \(\operatorname{Pic}(E)\). A numerically trivial line bundle on this projective surface is torsion after quotienting by its trivial connected Picard component. Its rational Chern class vanishes on the whole formal neighbourhood. The \(E\)-adic neighbourhoods are cofinal with the neighbourhoods over \(p\), since their supports agree. This proves the converse.

Linear algebra applied to the dual support sequence now says: the \(j\)-th local node coordinate vanishes on every global first-order deformation precisely when the image of (11) contains its pure coordinate covector. By the preceding paragraph this is precisely (10). Deleting all coloops leaves no new coloop: the deleted classes were a direct summand modulo the remaining exceptional curve space.

All singularities of \(Y'\) are now isolated canonical complete intersections, and every retained node has a nonzero local coordinate on some global first-order deformation. The deformation space of \(Y'\) is smooth, as used explicitly in Gross's proof of Theorem 3.8. Therefore each retained node has a nonempty open set of smoothing parameters.

Gross's Theorem 3.8 supplies a nonempty open set smoothing \(p\), since \(p\) is not a node. The theorem does not assert that the old nodes automatically smooth. Here their open sets are nonempty by the separate argument above. A smooth local deformation base is irreducible, so these finitely many open sets intersect. This gives a deformation smoothing every singularity of \(Y'\).

Finally \(H^2(Y',\mathcal O_{Y'})=0\), by rationality and the resolution \(X\). An ample line bundle extends along the chosen smoothing and remains ample after shrinking the base. Thus the smoothing can be chosen projective. The contraction \(X\to Y'\) is nontrivial and divisorial, so this is an actual projective extremal transition.

## Why unit flop intersection is insufficient

The earlier strict-Chern endpoint calculation forces \(E_j\cdot L_j=1\) along a directed ordinary-flop chain in the single point-prime setting. This numerical conclusion does not force normality of the strict transform.

There is a local analytic mechanism. Let

\[
X_{\mathrm{loc}}
=\operatorname{Tot}
  \bigl(\mathcal O_{\mathbb P^1}(-1)^{\oplus2}\bigr)
\]

with zero section \(L\). Choose two quadratic sections \(a(s),b(s)\) with no common zero. The equation

\[
a(s)u+b(s)v=0
\tag{12}
\]

defines a smooth divisor \(E_{\mathrm{loc}}\) containing \(L\). It is the total space of \(\mathcal O_{\mathbb P^1}(-3)\), and

\[
E_{\mathrm{loc}}\cdot L=1,\qquad L^2_{E_{\mathrm{loc}}}=-3.
\]

In the common blowup of the ordinary flop, the strict transform of this surface meets the exceptional \(\mathbb P^1\times\mathbb P^1\) in the graph of the degree-two map \([-b:a]\). After the other ruling is contracted, the normalization maps its conductor curve two-to-one onto the flopped curve. The new surface is nonnormal along that curve, with the two usual branch pinch points.

This is a realized analytic flop mechanism. It is not asserted to be a compact projective point-exceptional example. It shows why the implication “all intersection numbers equal one, hence all surface transforms are ordinary blowups at smooth points” is invalid without excluding contained flop centres. The anticanonical filtration argument above avoids this inference entirely.

## Remaining boundary

Within the stated single point-prime and relative-nef branch, a no-transition configuration cannot have \(1\le E^3\le4\). Combining this with the strict-Chern bound \(1\le E^3\le5\) leaves degree five in this branch.

If \(E\) is a smooth degree-five del Pezzo surface, the earlier [pencil and small-factor argument](degree-five-pencil-small-escape.md) applies. For a weak or nonnormal degree-five surface, the present argument produces a Gorenstein anticanonical model but does not extend that smooth-surface pencil theorem. Its anticanonical ring is no longer a complete intersection, so Gross's complete-intersection theorem cannot be invoked by the present route.

The note also does not prove that every global strict-Chern configuration reaches the required relative-nef single-prime geometry. It gives no uniform Picard bound, no new nef class of volume zero, and no exclusion of the already realized full-rank smooth degree-five trap outside its fixed contraction target.
