# A forced higher-order equation

Date: 2026-10-13. Status: an additional global consequence of the rank-nine second-jet defect. A determinant calculation forces an independent differential equation of order at most eight for symbol twist one, or five for twist two. For a rank-three quadratic symbol, either the resulting system has uniformly bounded generic rank, giving a conditional primitive-degree bound, or a cover of bounded degree carries a null codimension-one foliation. The foliation alternative remains uncontrolled, so there is no unconditional primitive-degree bound.

Subsequent result (2026-10-14): [finite-characteristic termination](primitive-characteristic-termination.md) now bounds the primitive degree in the rank-nine coprime-symbol branch, including the whole everywhere-rank-nine case. Its global jet-filtration argument removes the uncontrolled-foliation alternative as an obstruction to that bound, without asserting that the original two-equation subsystem itself has finite rank. The target-twist gap discussed below is separately closed in [primitive-global-operator.md](primitive-global-operator.md).

Extension in the twenty-first batch: [primitive-defective-jet-bound.md](primitive-defective-jet-bound.md) now bounds every generic second-jet rank below ten. Reducible quadratic symbols acquire a coprime additional equation by order five through [characteristic-line cutting](primitive-characteristic-line.md); their intermediate common-factor behavior is therefore controlled.

## Setting

Use the setting of [primitive-second-jet-defect.md](primitive-second-jet-defect.md): \(X\) is a smooth strict projective Calabi–Yau threefold, \(\operatorname{Pic}(X)/\mathrm{tors}=\mathbf Z[H]\), \(H\) is very ample, \(c_2(X)H=12\), and the second-jet evaluation has generic rank nine. Its dual kernel is

\[
D=H^{-(a+1)}\otimes P,
\qquad P\text{ torsion},\qquad 1\le a\le8.
\]

Write \(F=D^*=H^{a+1}\otimes P^{-1}\). Dualizing the inclusion of \(D\) gives a sheaf differential operator

\[
\mathcal P:H\longrightarrow F
\tag{1}
\]

of order two which annihilates every member of \(V=H^0(X,H)\). Its principal symbol is the section

\[
\sigma\in H^0(X,\operatorname{Sym}^2T_X\otimes H^a\otimes P^{-1}).
\]

The preceding note proves that \(\sigma\) has no divisorial zero. If second-jet evaluation has rank nine everywhere, \(\sigma\) is nowhere zero and \(a\in\{1,2\}\).

## Prolonged operator

For every \(k\ge2\), taking \((k-2)\)-jets of (1) induces the \(\mathcal O_X\)-linear morphism

\[
\mathcal P_k:J^k(H)\longrightarrow J^{k-2}(F).
\tag{2}
\]

At any point where \(\sigma\ne0\), this map is surjective. To see this, filter both jet bundles by order. The symbol map on their highest graded pieces is contraction with \(\sigma\):

\[
\operatorname{Sym}^k\Omega_X^1\otimes H
\longrightarrow
\operatorname{Sym}^{k-2}\Omega_X^1\otimes F.
\tag{3}
\]

The dual of (3), after suppressing the one-dimensional coefficients, is multiplication by a nonzero quadratic polynomial. Such multiplication is injective, so (3) is surjective. The same statement at each lower order proves surjectivity of (2) by induction. No nondegeneracy of the quadratic form is required here; a nonzero rank-one form also suffices.

Set \(K_k=\ker(\mathcal P_k)\). Since the symbol has no divisorial zero, the cokernel of (2) has codimension at least two. Thus \(K_k\) is torsion-free, and its rank and determinant are

\[
\operatorname{rk}K_k
=\binom{k+3}{3}-\binom{k+1}{3}
=(k+1)^2,
\tag{4}
\]

\[
\boxed{
c_1(K_k)\equiv
\left((k+1)^2-a\binom{k+1}{3}\right)H.
}
\tag{5}
\]

Indeed, the principal-part filtration and \(c_1(\Omega_X^1)=0\) give

\[
c_1(J^k(H))\equiv\binom{k+3}{3}H,
\qquad
c_1(J^{k-2}(F))\equiv(a+1)\binom{k+1}{3}H.
\]

A cokernel of codimension at least two contributes no first Chern class. If the original evaluation has constant rank nine, \(K_k\) is a vector bundle everywhere, but this stronger property is not needed in (4)–(5).

## Generated image cannot fill the prolonged kernel

Every section of \(H\) solves (1). Consequently

\[
E_k=\operatorname{im}[V\otimes\mathcal O_X\xrightarrow{j^k}J^k(H)]
\subset K_k.
\]

The torsion-free sheaf \(E_k\) is globally generated. If its rank were \((k+1)^2\), its determinant would have a nonzero section, and the inclusion \(E_k\subset K_k\) would give

\[
0\le c_1(E_k)\le c_1(K_k)
\]

in numerical degree against \(H^2\). The second inequality comes from the effective divisorial determinant of the torsion quotient. Therefore

\[
(k+1)^2-a\binom{k+1}{3}<0
\quad\Longrightarrow\quad
\boxed{\operatorname{rk}(j^k)<(k+1)^2.}
\tag{6}
\]

The following bounds are immediate:

| Symbol twist \(a\) | Order \(k\) at which (6) applies | Coefficient of \(H\) in \(c_1(K_k)\) |
| --- | --- | --- |
| One | Eight | \(-3\) |
| Two | Five | \(-4\) |
| Three | Four | \(-5\) |
| Four | Four | \(-15\) |
| Five through eight | Three | \(16-4a<0\) |

There is also a zero-determinant refinement. If the coefficient in (5) is zero and \(E_k\) has full rank, the determinant section of \(E_k\) has no divisor. The reflexive-extension argument from the preceding note then gives \(E_k\simeq\mathcal O_X^{(k+1)^2}\). Since the map \(V\to H^0(E_k)\) is injective, this forces \(\dim V\le(k+1)^2\). In particular, at \(a=4\) and \(k=3\), one obtains an additional equation already by order three whenever \(\dim V>16\), equivalently \(H^3>90\).

For the everywhere-rank-nine branch, the only twists are one and two. Thus the bounds eight and five hold without any assumption on higher evaluation rank or higher degeneracy loci.

## Independent principal symbol

The phrase “additional equation” has a precise meaning over the function field \(L=\mathbf C(X)\). Choose a rational trivialization of \(H\) and a separating transcendence basis of \(L/\mathbf C\). The corresponding commuting derivations identify the order filtration of the differential-operator ring \(\mathscr D_L\) with

\[
\operatorname{gr}\mathscr D_L\simeq L[\xi_1,\xi_2,\xi_3].
\]

Let \(I\subset\mathscr D_L\) be the left ideal of operators annihilating the rational functions representing all sections in \(V\). The operator \(\mathcal P\) belongs to \(I\). Its left multiples of order at most \(k\) have dimension \(\binom{k+1}{3}\): right multiplication by \(\mathcal P\) identifies them with operators of order at most \(k-2\). This is injective because the associated graded ring is a domain.

The rank inequality (6) says that \(I\) contains more operators of order at most \(k\) than these left multiples. Choose the least order \(m\) of an operator

\[
\mathcal Q\in I\setminus\mathscr D_L\mathcal P.
\]

Then \(3\le m\le k\). The lower bound follows from first-jet spanning and the assumption that the second-jet defect is exactly one. Put

\[
q=\operatorname{symb}_2(\mathcal P),
\qquad r=\operatorname{symb}_m(\mathcal Q).
\]

One has

\[
\boxed{q\nmid r.}
\tag{7}
\]

Otherwise choose an operator \(\mathcal R\) of order \(m-2\) with principal symbol \(r/q\). The difference \(\mathcal Q-\mathcal R\mathcal P\) has smaller order and still belongs to \(I\). Minimality of \(m\) puts that difference in \(\mathscr D_L\mathcal P\), contradicting the choice of \(\mathcal Q\).

This argument supplies an operator with rational coefficients. Multiplication by an appropriate equation of a pole divisor makes it a global twisted differential operator, but no numerical bound on that divisor or its twist has been established. It is not justified to assign \(\mathcal Q\) a particular globally controlled target line bundle.

## Finite characteristic direction

Suppose the generic tensor rank of \(\sigma\) is three. Then \(q\) is an absolutely irreducible homogeneous quadratic polynomial in three variables. Equation (7) makes \(q,r\) a regular sequence. Their common projective zero scheme

\[
Z(q,r)\subset\mathbf P(T^*_{X,\eta})\simeq\mathbf P^2_L
\]

is a zero-dimensional complete intersection of length

\[
\boxed{\operatorname{length}Z(q,r)=2m.}
\tag{8}
\]

It may be nonreduced and need not split into \(L\)-rational points. In particular, for the two constant-rank possibilities, its length is at most sixteen or ten, respectively. The characteristic scheme of the system generated by \(\mathcal P\) and \(\mathcal Q\) is contained in the affine cone over this scheme, together with the zero section; further differential consequences may remove some or all of its nonzero directions.

Finitely many projective characteristic directions do not imply a finite-dimensional local solution space. For example, in three complex coordinates,

\[
\mathcal P=\partial_1^2+\partial_2^2+\partial_3^2,
\qquad
\mathcal Q=\partial_3^m
\]

annihilate every function \(f(x_1+\mathrm i x_2)\), with \(f\) an arbitrary one-variable holomorphic function. Their symbols are coprime and have a finite common projective zero scheme, exactly as in (8). This is only a local differential-system example, not a polarized Calabi–Yau counterexample.

## Involutivity gives a foliation alternative

On a dense affine open set \(U\), trivialize the relevant line bundles and remove the poles of \(\mathcal Q\). Consider the coherent differential module

\[
\mathcal M=\mathcal D_U/(\mathcal D_U\mathcal P+\mathcal D_U\mathcal Q).
\]

The characteristic variety of a coherent differential module is coisotropic. This is the involutivity theorem of Gabber; an accessible primary proof is [Singh–Kumar, *On the involutivity of the characteristic variety*, Theorem 5.1](https://www.researchgate.net/publication/263610454_On_the_Involutivity_of_the_Characteristic_Variety), published in *Communications in Algebra* 42 (2014), 3607–3618, [DOI](https://doi.org/10.1080/00927872.2013.790393).

If \(\mathcal M\) has a nonzero characteristic component dominating \(U\), its projectivization is a generically finite cover of \(U\), of degree at most \(2m\), because it lies in the family of schemes (8). After normalizing and shrinking, this cover is étale and singles out a line of cotangent vectors. Write a local nonvanishing generator as \(\alpha\). The corresponding characteristic component is locally

\[
\Sigma=\{(x,t\alpha_x)\}\subset T^*U.
\]

It has dimension four. The ambient symplectic form restricts to

\[
d(t\alpha)=dt\wedge\alpha+t\,d\alpha.
\]

On the nonzero part of this cone, coisotropicity is equivalent to this two-form having rank two. Squaring it, and using the three-dimensionality of the base, gives

\[
d(t\alpha)^2=2t\,dt\wedge\alpha\wedge d\alpha.
\]

Consequently

\[
\boxed{\alpha\wedge d\alpha=0,\qquad q(\alpha)=0.}
\tag{9}
\]

Thus either the two-equation system is generically of finite rank, or a cover of degree at most \(2m\) carries a rational codimension-one foliation with null conormal for \(q\). Here “foliation” means an integrable algebraic distribution; the argument does not prove that its leaves are algebraic. The cover is only known to be étale after removing a divisor, and the foliation is only known to be regular on a dense open set. Its projective compactification can be ramified and the extended foliation can be singular. These facts prevent an immediate application of global Bott vanishing on a Calabi–Yau cover.

It is essential to apply this discussion to the two-equation subsystem. The full annihilator \(I\) already has a finite-dimensional differential module over \(L\): differential evaluation embeds \(\mathscr D_L/I\) into \(L^{\dim V}\). Its generic characteristic variety is therefore the zero section. Involutivity of the full annihilator alone supplies neither the foliation in (9) nor a bound on the dimension of \(V\).

## Uniform bound in the finite-rank alternative

The finite-rank branch of this dichotomy admits a uniform, albeit very large, bound depending only on the orders of \(\mathcal P\) and \(\mathcal Q\). It does not require a bound on their rational coefficient degrees. The following elementary filtered-algebra argument makes the distinction precise.

For a positive integer \(b\), let \(L(3,b)\) be the maximum length of a sequence \(\alpha_1,\ldots,\alpha_s\in\mathbf N^3\) such that

\[
|\alpha_i|\le b\,2^i,
\qquad
\alpha_i\not\le\alpha_j\quad(i<j),
\tag{10}
\]

where the second inequality is componentwise. This maximum is finite. Indeed, the tree of such finite sequences is finitely branching, while Dickson's lemma rules out an infinite branch; König's lemma therefore makes the tree finite. Exhaustive breadth-first traversal computes \(L(3,b)\), although this is not proposed as a practical calculation. Set

\[
B(3,b)=b\,2^{L(3,b)}.
\tag{11}
\]

Run the append-only left Buchberger algorithm in \(\mathscr D_L\), using a monomial order compatible with total differential order, starting from operators of order at most \(b\). For differential division and the Buchberger criterion, see [Ma–Sun–Wang, *On Computing Gröbner Bases in Rings of Differential Operators*, Proposition 3.1 and Theorem 4.4](https://arxiv.org/html/1004.2090v2). Over a coefficient field the leading-term syzygies reduce to the usual pair syzygies; the proof applies to the commuting derivations on \(L\). The relation

\[
\partial_i f=f\partial_i+\partial_i(f),\qquad f\in L,
\]

has lower-order correction, so leading differential monomials multiply just as commutative monomials do. Reduction by an operator with smaller leading monomial never increases total differential order. An S-pair made from operators of order at most \(D\) has order at most \(2D\), and so does its reduced remainder.

Each nonzero appended remainder has a leading exponent outside the monomial ideal of all earlier leading exponents. Its exponent therefore belongs to a sequence of the form (10), and its order is at most \(b2^i\) at the \(i\)-th insertion. There can be at most \(L(3,b)\) insertions. Thus the final differential Gröbner basis has order at most \(B(3,b)\). This proof uses only the differential order, not any degree of a rational coefficient. No claim that ordinary commutative Gröbner computations ignore the derivations of coefficients is involved.

Apply this to \(J=\mathscr D_L\mathcal P+\mathscr D_L\mathcal Q\), with \(b=m\). Let \(G=\operatorname{gr}J\subset S=L[\xi_1,\xi_2,\xi_3]\). Compatibility with total order makes the principal symbols of the resulting Gröbner basis generators of \(G\), in degrees at most \(B=B(3,m)\).

Suppose \(\mathscr D_L/J\) is finite-dimensional over \(L\). Then \(S/G\) is Artinian. Since \(q,r\) is a regular sequence, \(S/(q,r)\) is a one-dimensional Cohen–Macaulay graded ring, with finitely many associated homogeneous primes. Choose a linear form \(\ell\) outside those primes. Because \(G\) is not contained in any of them, its generators, multiplied by suitable powers of \(\ell\) to reach degree \(B\), span a vector space not contained in any of these primes. The infinite field \(L\) therefore permits a homogeneous

\[
h\in G_B
\]

outside all of them. Consequently \(q,r,h\) is a regular sequence, and

\[
\boxed{
\dim_L(\mathscr D_L/J)
=\operatorname{length}(S/G)
\le\operatorname{length}(S/(q,r,h))
=2m\,B(3,m).
}
\tag{12}
\]

After shrinking the base, a finite-rank differential module is a vector bundle with flat connection. Its local solution space has dimension at most its rank. All global sections in \(V\) are solutions of \(\mathcal P,\mathcal Q\), and remain linearly independent over \(\mathbf C\) on any nonempty analytic open set. Therefore (12) gives

\[
h^0(X,H)\le2m\,B(3,m),
\qquad
H^3\le12m\,B(3,m)-6,
\tag{13}
\]

where the second inequality uses \(h^0(X,H)=H^3/6+1\). In particular, twist one gives the uniform bound \(H^3\le96B(3,8)-6\) in this branch, and twist two gives \(H^3\le60B(3,5)-6\). These constants are deliberately coarse; finiteness, rather than a usable numerical threshold, is the point.

Thus an unbounded sequence within either rank-three-symbol branch would necessarily fall in the alternative with a nonzero characteristic component and the null foliation in (9). The result still does not control that alternative.

## Characteristic foliation need not bound leafwise rank

A further proposed bridge would replace the nonholonomic subsystem by a connection of uniformly bounded rank along its characteristic foliation. The following rational-coefficient model shows that finite characteristic support alone does not provide that bridge, even with a rank-three quadratic symbol and an order-three independent equation.

On \(\mathbf A^3\), put

\[
\mathcal P=\partial_x^2+\partial_y^2+\partial_z^2-\partial_z,
\qquad
\mathcal Q=\partial_y^3.
\tag{14}
\]

The principal quadratic has rank three. The common projective characteristic directions are \([1:0:\mathrm i]\) and \([1:0:-\mathrm i]\), with multiplicity, and their conormal foliations have rational first integrals \(x+\mathrm i z\) and \(x-\mathrm i z\).

Consider the formal generating function

\[
\Phi(t,s)=\exp\bigl(tx+sy+\lambda(t,s)z\bigr),
\qquad
\lambda(t,s)=\frac{1-\sqrt{1-4(t^2+s^2)}}2.
\tag{15}
\]

Since \(\lambda^2-\lambda+t^2+s^2=0\), every coefficient of \(\Phi\) is a polynomial solution of \(\mathcal P\). For \(0\le j\le2\), the coefficient \(\phi_{n,j}=[t^ns^j]\Phi\) has \(y\)-degree at most two, so also solves \(\mathcal Q\).

These solutions contain enough functions to give an affine embedding and second-jet rank nine. At the origin, the following nine coefficients suffice:

\[
\begin{gathered}
1,\quad x,\quad y,\quad xy,\quad
\frac{x^2}{2}+z,\quad\frac{y^2}{2}+z,\\
\frac{x^3}{6}+xz,\quad
\frac{x^2y}{2}+yz,\quad
\frac{x^4}{24}+\frac{x^2z}{2}+z+\frac{z^2}{2}.
\end{gathered}
\tag{16}
\]

Their second jets span the hyperplane defined by \(\mathcal P\); in particular, they have rank nine. The coordinates \(x,y,x^2/2+z\) already give a polynomial embedding of \(\mathbf A^3\). Adding arbitrarily many \(\phi_{n,0}\) preserves the equation and generic second-jet rank.

Nevertheless, the \(\phi_{n,0}\) are linearly independent over either characteristic first-integral field \(\mathbf C(x+\mathrm i z)\) or \(\mathbf C(x-\mathrm i z)\). For example, write \(u=x+\mathrm i z\) and substitute \(x=u-\mathrm i z\). Since \(\lambda(t,0)\) starts with \(t^2\), the polynomial \(\phi_{n,0}(u-\mathrm i z,z)\), viewed as a polynomial in \(z\) over \(\mathbf C(u)\), has degree exactly \(n\), with leading coefficient \((-\mathrm i)^n/n!\). Distinct degrees prove independence. The other sign is identical.

Thus the rational solution space can have unbounded rank over the field of first integrals of every characteristic foliation. Lower-order terms in the operator are essential to this phenomenon. This example is affine, and its selected solution spaces are not asserted to be complete linear systems on a projective Calabi–Yau threefold. It does, however, rule out obtaining the proposed bounded-rank leafwise connection from the characteristic scheme and bounded operator orders alone. A use of projective primitivity would need an additional global construction.

## Remaining step

The determinant argument uses the full annihilation condition, rather than only the existence of a positive symmetric tensor. It forces a second, symbolically independent equation at a bounded order. For a full-rank quadratic symbol, the remaining characteristic geometry consists of finitely many directions over the generic point.

The finite-rank alternative is now bounded by (13), without control of coefficient poles. The remaining obstruction is the alternative with a nonzero characteristic component: a null codimension-one foliation on a cover of degree at most sixteen or ten. The construction does not control the cover's branch divisor or the foliation's singularity. These missing bounds also prevent iteration of the global determinant argument with \(\mathcal Q\). No unconditional bound on \(h^0(X,H)\), and no global finite-type assertion for the two-equation system, is proved here.
