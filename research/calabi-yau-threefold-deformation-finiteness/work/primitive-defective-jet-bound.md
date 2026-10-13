# A bound for every defective second-jet branch

Date: 2026-10-14. Status: a new derived bound covering every generic second-jet rank below ten on the primitive very ample low-Chern ray. The remaining characteristic-line cases are closed by the [degreewise line-cut argument](primitive-characteristic-line.md), followed by the previously established [finite-characteristic termination theorem](primitive-characteristic-termination.md). This does not bound the generic rank-ten branch or settle unrestricted deformation finiteness.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold and suppose

\[
\operatorname{Pic}(X)/\mathrm{tors}=\mathbf Z[H],
\qquad H\text{ very ample},
\qquad c_2(X)H=12.
\]

Put \(V=H^0(X,H)\), \(d=H^3\), and

\[
r=\operatorname{rank}_{\mathrm{gen}}
\left[V\otimes\mathcal O_X\xrightarrow{j^2}J^2(H)\right].
\]

Then

\[
\boxed{
r\le9\quad\Longrightarrow\quad
d\le34001038676661445537530.
}
\tag{1}
\]

More precisely,

| Generic second-jet rank | Bound for \(H^3\) |
| --- | --- |
| At most seven | \(49002\) |
| Eight | \(7999999999494\) |
| Nine | \(34001038676661445537530\) |

The rank-nine bound improves to \(7999999999494\) whenever the quadratic symbol splits over \(\mathbf C(X)\), including a double factor.

These bounds permit arbitrary evaluation-rank drop along proper subsets. In rank nine, the quadratic symbol may have any tensor rank, and its low-rank factors may have zeros or singular distributions. There is no constant-rank, regular-foliation, or coefficient-pole hypothesis.

The constants are conservative. Their role is to prove uniform boundedness, not to provide a feasible enumeration threshold.

## A global operator from any quadratic defect

The argument can be organized without treating generic rank nine as a prerequisite for constructing the first operator. Write \(E_j=\operatorname{im}[V\otimes\mathcal O_X\to J^j(H)]\). Very ampleness makes first-jet evaluation surjective. Over \(K=\mathbf C(X)\), choose a rational trivialization of \(H\), let \(\mathscr D_K\) be the ring of differential operators, and let \(I\subset\mathscr D_K\) annihilate all rational functions representing \(V\).

If \(r\le9\), then \(I\) has a nonzero element \(P\) of order two. No nonzero element has order at most one. Saturate the rational line \(KP\) inside \((J^2(H))^*\). It gives a line bundle

\[
D\subset(J^2(H))^*
\]

contained in the full annihilator sheaf. Indeed, that annihilator is saturated because its quotient embeds in \(V^*\otimes\mathcal O_X\). A saturated rank-one subsheaf of a vector bundle on the smooth variety is reflexive, hence a line bundle.

The principal-symbol map gives a nonzero morphism

\[
D\otimes H\longrightarrow\operatorname{Sym}^2T_X.
\]

The restricted holonomy is \(SU(3)\), so \(\operatorname{Sym}^jT_X\) and \(\operatorname{Sym}^j\Omega_X^1\) are stable of slope zero for every \(j\ge1\), as used in the [characteristic norm lemma](primitive-characteristic-norm.md). Stability and primitivity therefore give

\[
D=H^{-(a+1)}\otimes T,
\qquad a\ge1,
\qquad T\text{ torsion}.
\tag{2}
\]

Its symbol has no divisorial zero. To verify this at a prime divisor, choose a generator of \(D\) over the corresponding discrete valuation ring. Its vector in \((J^2(H))^*\) is primitive by saturation. If its order-two symbol vanished in the residue field, the reduced functional would have order at most one and annihilate the specialized first jets of every section. First-jet spanning would make that reduced functional zero. The whole vector would then be divisible by the uniformizer, contradicting primitivity.

Dualizing produces a genuine global differential operator

\[
\mathcal P:H\longrightarrow D^*
\]

with the chosen rational principal symbol \(q\), up to a nonzero scalar in \(K\). The integer \(a\) need not have a uniform upper bound for what follows.

## The irreducible quadratic case

Suppose \(q\) is irreducible over \(K\). The prolongation

\[
\mathcal P_8:J^8(H)\longrightarrow J^6(D^*)
\]

is surjective wherever its symbol is nonzero. Since the symbol has no divisorial zero, its kernel has rank and first Chern class

\[
\operatorname{rank}\ker\mathcal P_8=165-84=81,
\qquad
c_1(\ker\mathcal P_8)=(81-84a)H\le-3H.
\tag{3}
\]

The generated jet image \(E_8\) lies in this kernel and has nonnegative determinant degree. It cannot have the full rank eighty-one. Equivalently, there is an annihilator outside \(\mathscr D_KP\) of order at most eight: left multiples of \(P\) through that order have dimension eighty-four, whereas (3) makes the full annihilator larger.

Choose such an operator \(Q\) of least order \(m\), where \(2\le m\le8\). Its leading symbol \(s\) is not divisible by \(q\). Otherwise subtracting a left multiple of \(P\) with matching leading symbol would produce an independent annihilator of smaller order. Irreducibility over \(K\) now gives

\[
\gcd(q,s)=1.
\tag{4}
\]

This includes a rank-two quadratic that becomes a pair of lines only after a quadratic field extension. Absolute irreducibility is unnecessary.

## The reducible quadratic case

Suppose \(q=\ell_1\ell_2\) over \(K\), with \(\ell_1=\ell_2\) allowed. The [characteristic-line theorem](primitive-characteristic-line.md) states:

> If a quadratic annihilator has rational linear factor \(\ell\), then an annihilator of order at most five has leading symbol not divisible by \(\ell\).

The mechanism works with the actual graded annihilator, degree by degree. Its simpler estimate first gives order eight. If all symbols through that order were divisible by \(\ell\), let \(L\subset T_X\) be its saturated line, with \(c_1(L)=-aH\), \(a\ge1\), and put \(F=\ker(\Omega_X^1\to L^*)\). After saturating each actual inverse-symbol space, contraction gives a kernel \(\operatorname{Sym}^jF\) and a quotient of rank \(t_j\le j\). Untwisting this quotient embeds it into \(\operatorname{Sym}^{j-1}\Omega_X^1\), so semistability supplies its determinant bound. Writing \(F_j=\ker(E_j\to E_{j-1})\), the actual jet increment satisfies

\[
c_1(F_j)
\le\left(3j+1-\frac{j(j+1)}2\right)H.
\tag{5}
\]

Summing the truncation exact sequences gives

\[
c_1(E_8)\le
\left[1+\sum_{j=1}^8\left(3j+1-\frac{j(j+1)}2\right)\right]H
=-3H,
\]

contradicting generation. This estimate absorbs arbitrary additional symbols and their lower-rank contraction images. It therefore needs no flatness or saturation threshold for a selected characteristic scheme.

The order-five refinement uses the second factor \(h\). Its annihilator \(U\subset\Omega_X^1\) has maximal slope at most \(-H^3/2\), by primitivity and cotangent stability. The untwisted contraction quotient lies in \(\operatorname{Sym}^{j-1}U\), whose maximal slope is at most \(-(j-1)H^3/2\). The resulting bound is \(c_1(F_j)\le(3j+1-j^2)H\) for \(1\le j\le5\), and its sum with \(c_1(F_0)\le H\) is \(-4H\). The line theorem supplies the detailed slope and saturation justification.

Apply the theorem to each distinct factor of \(q\). For a double factor, a single cutting operator already has coprime symbol. For two distinct factors, let \(Q_i\) avoid \(\ell_i\), with order \(m_i\le5\). Choose a linear symbol \(u\) divisible by neither factor. Left multiplication by an operator with symbol \(u^{5-m_i}\) raises \(Q_i\) to order five without changing avoidance of \(\ell_i\).

The resulting order-five symbols span a space contained in neither of the two divisibility subspaces \((\ell_i)_5\). A finite union of proper linear subspaces cannot exhaust a vector space over the infinite field \(K\). A suitable linear combination therefore gives one annihilator \(Q\) with

\[
\operatorname{ord}Q=5,
\qquad \gcd(q,\operatorname{symb}_5Q)=1.
\tag{6}
\]

Thus both irreducible and reducible cases produce a coprime pair of symbol degrees \((2,m)\), with \(m\le8\).

## Termination and the constants

The [finite-characteristic theorem](primitive-characteristic-termination.md) applies to any such pair, with arbitrary rational coefficients. Put \(n_0=2m\), and define

\[
D_0=m,
\qquad
D_{i+1}=n_0D_i+m(n_0+1)+2n_0
\quad(0\le i<n_0).
\]

It gives

\[
h^0(X,H)\le n_0D_{n_0},
\qquad
H^3\le6n_0D_{n_0}-6,
\tag{7}
\]

where the second inequality uses \(h^0(X,H)=H^3/6+1\). Taking \(m=8\) proves (1), using the previously evaluated value

\[
D_{16}=354177486215223391016.
\]

For generic rank eight, its quadratic annihilator space has dimension two. If a basis is coprime, \(m=2\) already suffices. Otherwise it has the form

\[
\ell\langle h_1,h_2\rangle
\]

with independent linear forms \(h_1,h_2\). In the line-cut argument, the contraction quotient now has rank at most one at every positive degree. Its determinant sum is negative already through order five:

\[
c_1(E_5)\le
\left[1+\sum_{j=1}^5\left(j+3-\frac{j(j+1)}2\right)\right]H
=-4H.
\]

There is consequently an annihilator of order at most five whose symbol \(s\) avoids \(\ell\). Choose \(h\in\langle h_1,h_2\rangle\) avoiding the finitely many linear factors of \(s\). Then \(\ell h\) and \(s\) are coprime. Equation (7) with \(m=5\) proves the second row of the table.

For generic rank at most seven, the [previous coprimality argument](primitive-characteristic-termination.md#the-lower-second-jet-rank) supplies a pair of quadratic symbols: failure of coprimality would force a nonzero generic kernel of the ordinary Gauss map, whose Plücker pullback \(H^4\) makes it finite. Equation (7) with \(m=2\) gives the first row.

## Scope

The remaining second-jet branch on this primitive very ample low-Chern ray is exactly generic rank ten. It may still have a proper evaluation-rank-drop locus. No bound for that branch follows from the present proof.

The broader [bounded-order defect theorem](primitive-bounded-order-defect.md) extends factor cutting to an annihilator of any fixed order \(k\), producing a coprime pair of symbol degrees \((k,5k-2)\) and then a uniform degree bound. Thus an unbounded-degree sequence in the stated primitive setting would eventually have generically surjective \(k\)-jet evaluation for every fixed \(k\). A uniform bound on the first defective order remains missing.

Before the Riemann–Roch substitution in (7), the argument is more general: primitive Picard rank one, slope-stability of all cotangent symmetric powers of numerical first Chern class zero, and a first-jet-spanning section space with defective second jets give the same uniform section-dimension bound. The low-Chern identity is used to express the bound for \(H^3\) in the displayed form. This observation does not supply a uniformly bounded initial annihilator order when second jets have full generic rank.

The [mixed characteristic-curve formula](primitive-characteristic-curve.md) separately controls determinant growth for fixed curve schemes with embedded or nilpotent residual points. The direct line-cut argument is stronger for the present purpose because it follows every actual graded symbol space and never assumes that a fixed selected scheme remains unchanged.

No argument here treats arbitrary Picard number, removes the very-ampleness hypothesis, or settles unrestricted deformation finiteness.
