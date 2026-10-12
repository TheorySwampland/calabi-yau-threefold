# An infinitesimal neighborhood of a null curve

Date: 2026-10-12. Status: new derived formal-neighborhood theorem with proof. No analytic or projective contraction is asserted. Independent review remains pending.

Every infinitesimal neighborhood of a finite connected reduced null-curve union has vanishing \(H^1(\mathcal O)\). Every line bundle of multidegree zero on the reduced union is formally trivial there. For a smooth null curve, this restricts its normal bundle to \((-1,-1)\), \((0,-2)\), or \((1,-3)\), and the last type requires a specific non-split neighborhood.

## Setting and input

Keep the non-elementary rank-four Lorentz setting of [quotient-null-curve.md](quotient-null-curve.md). Thus \(Y\) is a smooth projective strict Calabi–Yau threefold with finite fundamental group,
\[
W=\ker\bigl(c_2(Y):N^1(Y)_{\mathbb Q}\longrightarrow\mathbb Q\bigr)
\]
has dimension three, and the actual automorphism image on \(W_{\mathbb R}\) is a non-elementary integral Lorentz group. Its complex representation \(W_{\mathbb C}\) remains irreducible on every finite-index subgroup.

Choose an integral divisor \(D\) in the relative interior of the full nef \(c_2\)-null face and write \(L=\mathcal O_Y(D)\). The earlier results give
\[
\nu(D)=2,\qquad H^0(Y,mD)=0\quad(m>0),\qquad
H^i(Y,mD)=0\quad\text{for every }i\text{ and }m\gg0.
\tag{1}
\]
Every common null curve is a smooth rational curve with finite full-automorphism orbit. Every finite connected reduced union \(Z\) of these curves satisfies
\[
H^0(Z,\mathcal O_Z)=\mathbb C,\qquad
H^1(Z,\mathcal O_Z)=0.
\tag{2}
\]
Every class in \(W\) has degree zero on each component of \(Z\). Its stabilizer \(A\le\operatorname{Aut}(Y)\) has finite index.

The cohomological input is [Liu–Svaldi, *Rational curves and strictly nef divisors on Calabi–Yau threefolds*, Lemma 3.2, pp. 1588–1589](https://ems.press/content/serial-article-files/26684). As explained in the preceding note, \(D\) is ample on a very general hyperplane section, so this lemma applies to every torsion-free ideal sheaf \(\mathcal I_T\). Together with (1), it yields
\[
H^1(T,L^{\otimes m}|_T)=0\qquad(m\gg0)
\tag{3}
\]
for every fixed closed subscheme \(T\subset Y\) of dimension at most one. The threshold can depend on \(T\); no uniformity in the thickening order is needed.

## The formal-neighborhood theorem

Let \(\mathcal I=\mathcal I_Z\), and use the convention
\[
Z_n=V(\mathcal I^n),\qquad n\ge1,
\tag{4}
\]
so \(Z_1=Z\).

**Theorem.** For every \(n\ge1\),
\[
H^1(Z_n,\mathcal O_{Z_n})=0.
\tag{5}
\]
The restriction map \(\operatorname{Pic}(Z_n)\to\operatorname{Pic}(Z)\) is an isomorphism. Any line bundle on \(Y\) which is trivial on \(Z\), in particular any line bundle whose class lies in \(W\), is trivial on the formal completion of \(Y\) along \(Z\).

The argument uses the actual automorphism action and the ideal-sheaf vanishing (3). It does not require a smooth semipositive metric on \(L\).

### The additive description of a nilpotent Picard group

Let \(\mathcal J_n=\mathcal I/\mathcal I^n\) be the nilradical of \(\mathcal O_{Z_n}\). In characteristic zero, the finite logarithm series gives an equivariant isomorphism of sheaves of abelian groups
\[
1+\mathcal J_n\xrightarrow{\;\log\;}\mathcal J_n.
\tag{6}
\]
The exact sequences of units and of additive sheaves, together with (2), show
\[
\ker\bigl(\operatorname{Pic}(Z_n)\longrightarrow\operatorname{Pic}(Z)\bigr)
\simeq H^1(Z_n,\mathcal J_n)
\simeq H^1(Z_n,\mathcal O_{Z_n}).
\tag{7}
\]
Here global units on \(Z\) are nonzero constants and lift to \(Z_n\), and \(H^2(\mathcal J_n)=0\) because its support has dimension one. Thus the restriction on Picard groups is surjective. The kernel is the indicated complex vector group, canonically and \(A\)-equivariantly.

In particular, if (5) holds at order \(n-1\), every \(W\)-line bundle is trivial on \(Z_{n-1}\). Numerical multidegree zero on the reduced arithmetic-genus-zero curve means triviality there.

### The connecting-map calculation

Assume inductively that (5) holds at order \(n-1\), and put
\[
\mathcal M=\mathcal I^{n-1}/\mathcal I^n,\qquad
V_n=H^1(Z_n,\mathcal O_{Z_n}).
\tag{8}
\]
The sheaf \(\mathcal M\) is annihilated by \(\mathcal I\), hence is a sheaf on the reduced curve \(Z\). Its square in \(\mathcal O_{Z_n}\) is zero.

Trivialize \(L|_{Z_{n-1}}\), and lift the trivialization locally to \(Z_n\). Its transitions take the form \(1+\lambda_{ij}\), with \(\lambda_{ij}\in\mathcal M\). Let
\[
\ell\in H^1(Z,\mathcal M)
\]
be the resulting extension class. Tensor power \(m\) replaces it by \(m\ell\).

Let \(\delta_0\) be the connecting map of
\[
0\longrightarrow\mathcal M
\longrightarrow\mathcal O_{Z_n}
\longrightarrow\mathcal O_{Z_{n-1}}
\longrightarrow0.
\]
Every global function \(f\) on \(Z_{n-1}\) restricts to a constant
\[
\varepsilon(f)\in H^0(Z,\mathcal O_Z)=\mathbb C.
\]
Since \(\mathcal I\mathcal M=0\), the corresponding connecting map after twisting by \(L^{\otimes m}\) is
\[
\delta_m(f)=\delta_0(f)+m\,\varepsilon(f)\ell.
\tag{9}
\]
This formula follows directly by comparing the local lifts on overlaps. A global nilpotent function acts trivially on \(\mathcal M\), while the constant function \(1\) lifts globally and satisfies \(\delta_0(1)=0\).

It follows that
\[
\operatorname{im}\delta_m
=\operatorname{im}\delta_0+\mathbb C(m\ell).
\]
Because \(H^1(\mathcal O_{Z_{n-1}})=0\), the cohomology exact sequence identifies
\[
H^1(Z_n,L^{\otimes m}|_{Z_n})
\simeq
V_n/\mathbb C(m\bar\ell),
\tag{10}
\]
where \(\bar\ell\) is the image of \(\ell\) in \(V_n\). Under (7), \(\bar\ell\) is the class of \(L|_{Z_n}\).

Equation (3), for one sufficiently large positive \(m\), therefore implies
\[
\dim_{\mathbb C}V_n\le1.
\tag{11}
\]

### Equivariance completes the induction

All \(W\)-line bundles are trivial on \(Z_{n-1}\) by the induction hypothesis. Restriction to \(Z_n\), followed by (7), gives an \(A\)-equivariant homomorphism
\[
r_n:W_{\mathbb Q}\longrightarrow V_n.
\tag{12}
\]
Possible torsion in \(\operatorname{Pic}(Y)\) maps to zero in the additive vector group. Thus rationalization is legitimate, and (12) extends to an equivariant complex-linear map
\[
(r_n)_{\mathbb C}:W_{\mathbb C}\longrightarrow V_n.
\]
The domain is an irreducible three-dimensional representation of \(A\), whereas (11) bounds the target dimension by one. Hence \(r_n=0\).

In particular \(\bar\ell=0\). Equation (10) and the vanishing (3) now force \(V_n=0\), proving the induction. The base is (2).

Equation (7) then proves the Picard-group assertion at every finite order. Compatible formal trivializations can be chosen: the global unit groups are constants times nilpotent units, and logarithm identifies the latter with finite-dimensional vector spaces. Images at a fixed order form descending chains of vector subspaces, so they stabilize. This Mittag–Leffler property removes the compatibility obstruction for the finite-order trivializations. \(\square\)

## An arbitrary supported subscheme

**Corollary.** Every closed subscheme \(T\subset Y\) whose set-theoretic support is contained in a fixed finite connected reduced null-curve union \(Z\) satisfies
\[
H^1(T,\mathcal O_T)=0.
\tag{13}
\]
If \(T\ne\varnothing\), then
\[
\chi(T,\mathcal O_T)=h^0(T,\mathcal O_T)\ge1.
\tag{14}
\]

**Proof.** Some power of \(\mathcal I_Z\) is contained in \(\mathcal I_T\), so \(T\subset Z_n\) for sufficiently large \(n\). In
\[
0\longrightarrow\mathcal K
\longrightarrow\mathcal O_{Z_n}
\longrightarrow\mathcal O_T
\longrightarrow0,
\]
the kernel has support of dimension at most one, so \(H^2(\mathcal K)=0\). Equation (5) gives (13); dimension at most one then gives (14). \(\square\)

Thus the arithmetic-genus restriction extends to nonreduced structures: no such one-dimensional \(T\) can have arithmetic genus at least one. A nonreduced connected curve may have negative arithmetic genus, which is compatible with this conclusion.

## The normal bundle of a smooth null curve

Let \(C\simeq\mathbb P^1\) be a common null curve. Adjunction and the splitting theorem on \(\mathbb P^1\) give
\[
N_{C/Y}\simeq\mathcal O_{\mathbb P^1}(a)
\oplus\mathcal O_{\mathbb P^1}(-a-2),
\qquad a\ge-1.
\tag{15}
\]
For its first nonreduced neighborhood \(C_2=V(\mathcal I_C^2)\),
\[
0\longrightarrow N_{C/Y}^*
\longrightarrow\mathcal O_{C_2}
\longrightarrow\mathcal O_C
\longrightarrow0.
\]
The constant section lifts, and \(H^1(\mathcal O_C)=0\), so
\[
H^1(C_2,\mathcal O_{C_2})
\simeq H^1(C,N_{C/Y}^*).
\]
By (5), this is zero. Equation (15) then forces \(a\le1\).

**Corollary.** A smooth common null curve has one of the three normal bundles
\[
\boxed{
\mathcal O(-1)\oplus\mathcal O(-1),\quad
\mathcal O\oplus\mathcal O(-2),\quad
\mathcal O(1)\oplus\mathcal O(-3).
}
\tag{16}
\]

There is also an explicit finite-order function count, independent of these three types:
\[
h^0(C_n,\mathcal O_{C_n})
=\sum_{j=1}^n j^2
=\frac{n(n+1)(2n+1)}6.
\tag{17}
\]
Indeed the associated graded pieces are \(\operatorname{Sym}^kN_{C/Y}^*\) for \(0\le k<n\), of rank \(k+1\) and degree \(k(k+1)\). Their Euler characteristics are \((k+1)^2\); additivity and (5) prove (17).

## A required non-split neighborhood

For the last type in (16),
\[
N_{C/Y}^*=\mathcal O(-1)\oplus\mathcal O(3),\qquad
\operatorname{Sym}^2N_{C/Y}^*
=\mathcal O(-2)\oplus\mathcal O(2)\oplus\mathcal O(6).
\tag{18}
\]
Consequently
\[
H^0(N_{C/Y}^*)\simeq\mathbb C^4,\qquad
H^1(\operatorname{Sym}^2N_{C/Y}^*)\simeq\mathbb C.
\]
The extension defining \(C_3=V(\mathcal I_C^3)\) has a connecting map
\[
H^0(C_2,\mathcal O_{C_2})
\longrightarrow H^1(C,\operatorname{Sym}^2N_{C/Y}^*).
\]
It kills constants. Since \(H^1(C_3,\mathcal O_{C_3})=0\), its restriction must be surjective:
\[
\boxed{\;
H^0(C,N_{C/Y}^*)\simeq\mathbb C^4
\ \twoheadrightarrow\
H^1(C,\operatorname{Sym}^2N_{C/Y}^*)\simeq\mathbb C.
\;}
\tag{19}
\]
Thus this neighborhood cannot be the split one coming from the total space of the normal bundle. The nonlinear extension data must kill the indicated cohomology.

For example, there cannot be an embedded triple structure supported on \(C\) whose associated graded sheaves are
\[
\mathcal O_C,\quad\mathcal O_C(-1),\quad\mathcal O_C(-2).
\]
Such a structure would have \(\chi(\mathcal O)=1+0-1=0\), contradicting (14).

## Scope of the conclusion

The theorem provides formal triviality, vanishing on every supported thickening, the normal-bundle restriction (16), and the nonlinear requirement (19). These are additional geometric constraints beyond the earlier free permutation of reduced connected components.

It does not produce a null curve, a convergent analytic trivialization, or a contraction. In particular, (16) alone is not used as a contractibility criterion. The earlier argument still excludes a nonconstant projective morphism contracting a null curve. A passage from the formal conclusion here to an analytic contraction would require a separate theorem with its exact hypotheses checked.

For the precise local distinction, [Hua–Keller, *Cluster categories and rational curves*, Introduction, p. 1](https://arxiv.org/pdf/1810.00749v6), records contractibility of \((-1,-1)\)-curves and the contractible-or-movable alternative for \((0,-2)\)-curves. Thus an isolated \((0,-2)\)-curve is in the contractible case. Their §6, immediately before Conjecture 6.8 on p. 44, records a rigid \((1,-3)\)-curve which is not noncommutatively rigid and hence is not contractible in their small-contraction sense. Definition 2.9 concerns a local small birational contraction; it does not supply a global projective contraction of \(Y\).

These statements leave open whether the stronger vanishing (5) eliminates the noncontractible \((1,-3)\) case. The theorem above supplies that extra formal condition, without treating it as an established contractibility criterion.
