# A divisorial transition with optimized movable volume dropping from eight to one

## Result and scope

There is a projective geometric transition of smooth strict Calabi–Yau threefolds

\[
X\xrightarrow{g}Y_0\rightsquigarrow Z
\tag{1}
\]

for which the minimum volume of an integral big movable divisor is exactly

\[
\mu_{\mathrm{mov}}(X)=8,
\qquad
\mu_{\mathrm{mov}}(Z)=1.
\tag{2}
\]

The calculation controls the entire integral movable spectrum on both sides, including every smooth Calabi–Yau flop model. The contraction \(g\) is **divisorial**: it contracts a smooth quadric surface to an order-two hyperconifold. Thus (2) disproves optimized monotonicity for unrestricted geometric transitions, but supplies no counterexample to optimized monotonicity for **small** transitions. The small-transition question and the previously studied \((20,20)\to(18,21)\) example remain unresolved.

This note gives the construction and a complete argument for (2). The result is new within this research record and is pending independent review.

## Smooth source and its integral Picard group

Work over \(\mathbb C\). Use the quotient convention for

\[
p:B=\mathbb P_{\mathbb P^2}
\bigl(\mathcal O\oplus\mathcal O(2)\bigr)
\longrightarrow\mathbb P^2,
\qquad
h=p^*\mathcal O_{\mathbb P^2}(1),
\qquad
\xi=\mathcal O_B(1).
\tag{3}
\]

The projective bundle formula gives

\[
\operatorname{Pic}(B)=\mathbb Zh\oplus\mathbb Z\xi,
\qquad
h^3=0,
\qquad
\xi^2=2h\xi,
\qquad
\int_B h^2\xi=1.
\tag{4}
\]

The quotient onto the trivial summand defines a section \(S\simeq\mathbb P^2\). Its class and restrictions are

\[
S=\xi-2h,
\qquad
\xi|_S=\mathcal O_S,
\qquad
h|_S=\mathcal O_{\mathbb P^2}(1),
\qquad
N_{S/B}=\mathcal O_{\mathbb P^2}(-2).
\tag{5}
\]

Both \(h\) and \(\xi\) are globally generated. Their positive combinations are ample, and

\[
-K_B=2\xi+h.
\tag{6}
\]

Choose a general branch divisor \(R\in|4\xi+2h|=|-2K_B|\). This system is globally generated and ample. Bertini gives smooth \(R\), and its restriction to \(S\) is a smooth conic: the restriction map onto \(H^0(S,\mathcal O_S(2))\) is surjective, as is also immediate from the coefficient presentation below.

Let \(\pi:X\to B\) be the double cover associated with the line bundle \(-K_B\) and branch section \(R\). It is smooth and connected, and

\[
K_X\simeq\mathcal O_X,
\qquad
\pi_*\mathcal O_X=\mathcal O_B\oplus K_B,
\qquad
H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0.
\tag{7}
\]

Here the cohomology follows because \(B\) is a projective bundle over \(\mathbb P^2\), followed by Serre duality for the \(K_B\) summand.

The precise cyclic-cover Lefschetz input is Proposition 1.11 of [Lanteri–Struppa, *Topological properties of cyclic coverings branched along an ample divisor*](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/AD48945081F3F0A6EC3BCCAFFAB9126C/S0008414X00000547a.pdf/topological-properties-of-cyclic-coverings-branched-along-an-ample-divisor.pdf#page=4): for a cyclic cover of smooth projective varieties of dimension \(k\), with smooth ample branch, the induced map on integral homology is an isomorphism through degree \(k-1\). All these hypotheses hold here. Taking \(k=3\) and applying the universal coefficient theorem gives an integral isomorphism \(\pi^*:H^2(B,\mathbb Z)\to H^2(X,\mathbb Z)\). The exponential sequence and (7) therefore give

\[
\operatorname{Pic}(X)=\mathbb ZH\oplus\mathbb ZD,
\qquad
H=\pi^*h,
\qquad
D=\pi^*\xi.
\tag{8}
\]

In particular, these are an integral basis, not merely a basis up to finite index.

The inverse image \(E=\pi^{-1}(S)\) is the double cover of \(\mathbb P^2\) branched along a smooth conic, hence a smooth quadric. Thus

\[
E\simeq\mathbb P^1\times\mathbb P^1,
\qquad
E=D-2H,
\qquad
H|_E=\mathcal O_E(1,1),
\qquad
D|_E=\mathcal O_E.
\tag{9}
\]

## Full movable cone and exact minimum

Write an arbitrary integral divisor class as \(M=aH+bD\), with \(a,b\in\mathbb Z\). The morphism \(f=p\pi:X\to\mathbb P^2\) has a general fibre \(C\) that is a smooth double cover of \(\mathbb P^1\) branched at four points. Its intersection numbers are

\[
H\cdot C=0,
\qquad
D\cdot C=2,
\qquad
M\cdot C=2b.
\tag{10}
\]

These curves cover \(X\), so every effective divisor has \(b\geq0\).

Take a ruling curve \(\ell\) on \(E\). By (9), \(M\cdot\ell=a\). If \(a<0\), every effective divisor in every positive multiple of \(M\) contains \(E\): otherwise a general ruling curve is not contained in that effective divisor and has nonnegative intersection with it. Since the ruling curves cover \(E\), this contradicts the negative degree. Such a class cannot be movable.

Conversely, \(H\) and \(D\) are globally generated, so every nonnegative integral combination is globally generated. The same inequalities apply to limits of movable classes. Consequently

\[
\overline{\operatorname{Mov}}(X)
=\operatorname{Nef}(X)
=\mathbb R_{\geq0}H+\mathbb R_{\geq0}D.
\tag{11}
\]

Using the degree of \(\pi\) and (4), one obtains

\[
H^3=0,
\qquad
H^2D=2,
\qquad
HD^2=4,
\qquad
D^3=8.
\tag{12}
\]

All movable classes in (11) are nef. They are big precisely when \(b>0\). The complete integral big movable volume spectrum is therefore

\[
\Sigma_{\mathrm{mov}}(X)
=\left\{
6a^2b+12ab^2+8b^3:
a\in\mathbb Z_{\geq0},\ b\in\mathbb Z_{\geq1}
\right\}.
\tag{13}
\]

Its minimum is \(8\), attained by \(D\). This is an exhaustion of the integral movable lattice, not an estimate obtained from a selected polarization. Under a flop, strict transform identifies integral divisor classes and their section spaces; a nef big divisor on any smooth Calabi–Yau flop model gives a big movable divisor on \(X\) with the same volume. Hence no alternative flop chamber reduces this minimum.

## Explicit contraction and projective smoothing

Use homogeneous coordinates \(r,q,p\) on the base \(\mathbb P^2\), and let \(q_{2i}(r,q,p)\) be general homogeneous forms of the indicated degrees. In Cox coordinates on \(B\), write

\[
\deg(r)=\deg(q)=\deg(p)=h,
\qquad
\deg(x)=\xi,
\qquad
\deg(s)=\xi-2h,
\qquad
S=(s=0).
\tag{14}
\]

Every section of \(4\xi+2h\) has the form

\[
R=x^4q_2+x^3s q_4+x^2s^2q_6+xs^3q_8+s^4q_{10}.
\tag{15}
\]

Thus the branch choice made above is exactly a general choice of the five forms; no further special condition on the branch family is being imposed. The double-cover coordinate \(z\) has degree \(2\xi+h\), and \(X\) is given by \(z^2=R\).

Consider the projective family

\[
\mathcal Y_t:
\theta^2=tT^5+T^4q_2+T^3q_4+T^2q_6+Tq_8+q_{10}
\subset\mathbb P(1,1,1,2,5)_{r,q,p,T,\theta}.
\tag{16}
\]

The equation has weighted degree ten. Its graded coordinate ring is free over \(\mathbb C[t]\), since the equation is monic in \(\theta^2\), so this is a flat projective family. General coefficients can be chosen so that the central branch (15) is smooth, \(q_2\) is nondegenerate, and a general nonzero fibre of (16) is quasismooth. These are simultaneous nonempty open conditions on the coefficient space. For the last condition, nonemptiness follows from the quasismooth Fermat member \(\theta^2=T^5+r^{10}+q^{10}+p^{10}\). Remove the finitely many bad nonzero parameter values and choose a smooth fibre \(Z\).

The precise relation between (15) and the central fibre \(Y_0=\mathcal Y_0\) is the graded-ring isomorphism

\[
\bigoplus_{m\geq0}H^0(X,mD)
\simeq
\left(
\frac{\mathbb C[r,q,p,T,\theta]}
{(\theta^2-T^4q_2-T^3q_4-T^2q_6-Tq_8-q_{10})}
\right)^{(2)},
\tag{17}
\]

where the right side is the second Veronese, regraded so that weighted degree \(2m\) has degree \(m\).

Here is a direct verification, which also avoids an ambiguous pullback of an odd weighted line bundle. Write a weighted monomial modulo the quadratic relation in the form \(r^\alpha T^j\theta^\varepsilon\), where \(\varepsilon\in\{0,1\}\), \(k=|\alpha|\), and \(k+2j+5\varepsilon=2m\). Its image is

\[
r^\alpha T^j\theta^\varepsilon
\longmapsto
s^{(k+\varepsilon)/2}r^\alpha x^jz^\varepsilon
\in H^0(X,mD).
\tag{18}
\]

The exponent is integral because \(k\equiv\varepsilon\pmod2\). Formula (15) verifies the multiplication relation. The invariant summand of

\[
H^0(X,mD)
=H^0(B,m\xi)
\oplus H^0\bigl(B,(m-2)\xi-h\bigr)
\tag{19}
\]

has exactly the monomials in (18) with \(\varepsilon=0\). For the second summand, its Cox monomials have \(x\)-exponent \(j\), \(s\)-exponent \(i\), and base degree \(2i-1\), with \(i+j=m-2\); after multiplication by \(z\), they are exactly (18) with \(\varepsilon=1\). This proves (17), including surjectivity in every degree.

Since \(D\) is semiample, (17) defines a projective morphism \(g:X\to Y_0\). It is birational: the full section ring of a big divisor has degree-zero fraction field \(\mathbb C(X)\). The normality of the complete section ring also proves that \(Y_0\) is normal. The morphism defined by \(\xi\) on \(B\) contracts exactly \(S\) to the vertex of \(\mathbb P(1,1,1,2)\) and is an isomorphism elsewhere. Consequently the curves with \(D\)-degree zero are precisely the curves in \(E\). The contraction \(g\) contracts \(E\) to one point and is an isomorphism outside \(E\).

That point is \(o=[0:0:0:1:0]\). On the index-two chart \(T=1\), the local cover of \(Y_0\) has equation

\[
\theta^2=q_2(r,q,p)+q_4(r,q,p)+q_6(r,q,p)+q_8(r,q,p)+q_{10}(r,q,p),
\tag{20}
\]

with the residual \(\mu_2\)-action negating all four coordinates. The quadratic part is nondegenerate, so the cover has an ordinary double point, and the involution acts freely away from its vertex. Thus \(o\) is an order-two hyperconifold and is the only singularity of \(Y_0\).

Weighted adjunction gives \(K_{Y_0}\simeq\mathcal O_{Y_0}\). The contraction is crepant: if \(K_X=g^*K_{Y_0}+aE\), then restriction to a ruling curve and \(E|_E=\mathcal O_E(-2,-2)\) force \(a=0\). Formula (16) therefore gives the asserted projective divisorial transition.

## Target spectrum and Hodge number

A quasismooth nonzero fibre of (16) avoids both singular points of the ambient weighted projective space. At the weight-two point the term \(tT^5\) is nonzero, and at the weight-five point \(\theta^2\) is nonzero. Points with both \(T\) and \(\theta\) nonzero have trivial stabilizer because \(\gcd(2,5)=1\). Thus \(Z\) is smooth and

\[
L=\mathcal O_Z(1)
\quad\text{is an ample line bundle},
\qquad
L^3=\frac{10}{1\cdot1\cdot1\cdot2\cdot5}=1.
\tag{21}
\]

Theorem 3.2.4 of [Dolgachev, *Weighted projective varieties*](https://sites.lsa.umich.edu/idolga-new/wp-content/uploads/sites/1467/2024/08/weighted82.pdf#page=21) gives \(\operatorname{Pic}(Z)\simeq\mathbb Z\) and the required intermediate structure-sheaf cohomology vanishing for a quasismooth weighted complete intersection of dimension three. Theorem 3.3.4 gives \(K_Z=\mathcal O_Z(10-10)=\mathcal O_Z\). Since \(L\) is an ample integral line bundle of cube one, it must generate this Picard group: writing \(L=kA\) for an integral ample generator gives \(1=k^3A^3\), hence \(k=1\). It follows that

\[
\Sigma_{\mathrm{mov}}(Z)=\{n^3:n\in\mathbb Z_{\geq1}\},
\qquad
\mu_{\mathrm{mov}}(Z)=1.
\tag{22}
\]

For orientation, the Hodge pairs are

\[
(h^{1,1},h^{2,1})(X)=(2,144),
\qquad
(h^{1,1},h^{2,1})(Z)=(1,145).
\tag{23}
\]

These follow directly from the construction. On \(B\), \(e(B)=6\), \(c_1(B)^3=62\), and \(c_1(B)c_2(B)=24\). Adjunction for \(R\in|2c_1(B)|\) gives

\[
e(R)=2c_1(B)c_2(B)+4c_1(B)^3=296,
\qquad
e(X)=2e(B)-e(R)=-284.
\tag{24}
\]

For the smooth weighted decic, the weighted Euler sequence and adjunction give

\[
e(Z)
=\frac{1^3+1^3+1^3+2^3+5^3-10^3}{3}\,L^3
=-288.
\tag{25}
\]

Together with the integral Picard ranks and \(e=2(h^{1,1}-h^{2,1})\), these give (23).

## Boundary for the small-transition question

The drop \(8\to1\) survives optimization over every integral movable class, so an unrestricted geometric-transition theorem cannot assert \(\mu_{\mathrm{mov}}(X)\leq\mu_{\mathrm{mov}}(Z)\). Its obstruction is visible in the full cone: one boundary ray of (11) gives the genus-one fibration, while the other contracts the divisor \(E\).

In particular, this example does not conceal a small contraction on another chamber. The two boundary contractions of its nef cone are respectively of fibre type and divisorial; an interior nef class is ample. There is no small contraction from \(X\) and hence no first flop to a distinct smooth projective Calabi–Yau model. The unresolved small-transition problem therefore retains an essential hypothesis that this explicit counterexample does not satisfy.
