# Arithmetic restriction on a transported four conifold cluster

Date: 2026-10-14. A finite node with characteristic polynomial \(\Phi_{12}\) cannot arise from four primitive integral conifold transvections, even after arbitrary braid transport. The order-ten alternative survives the mod-two and mod-three restrictions found here.

Correction, 2026-10-14: the [actual finite-cluster construction](period-actual-finite-cluster.md) supplies a fixed braid yielding a \(\Phi_{10}\) block for every \(n\). The period-action convention identifies a parabolic weight \(\alpha\) with eigenvalue \(e^{+2\pi i\alpha}\). With this corrected sign, the [Hodge exclusion](period-actual-finite-cluster.md#hodge-exclusion) rules out the required CY-type VHS for both that block and the explicit integral example on every five-point sphere. Their earlier claimed Hodge matching is withdrawn; all arithmetic statements below remain valid.

This sharpens the [mixed four-cluster calculation](period-mixed-four-cluster.md). Its real order-twelve Hodge construction remains valid, but cannot identify its four conifold monodromies with primitive unit transvections on a single unimodular integral symplectic lattice. The order-ten integral example remains compatible with the arithmetic tests below.

## Universal parity obstruction

Let \(L\) be a unimodular symplectic lattice of rank four, and let \(Q\in\operatorname{Sp}(L)\) be a product of an even number of primitive unit transvections or their inverses. Then

\[
\boxed{\operatorname{char}_Q(x)\ne\Phi_{12}(x)=x^4-x^2+1.}
\tag{1}
\]

The statement does not require the transvection signs to agree or their vectors to be independent.

Reduce \(L\) modulo two. Its six odd quadratic refinements are the forms

\[
q_{a,b}(x,y)=x\cdot y+a\cdot x+b\cdot y,
\qquad a,b\in\mathbf F_2^2,\quad a\cdot b=1.
\tag{2}
\]

The symplectic group acts faithfully on these six forms. Their coefficient vectors \((a_1,a_2,b_1,b_2)\), in lexicographic order, are

\[
0101,\quad0111,\quad1010,\quad1011,\quad1101,\quad1110.
\tag{3}
\]

Differences of pairs in this list span the full dual vector space. Thus an element fixing all six forms fixes every linear form and is the identity.

Every nonzero symplectic transvection acts as one transposition on this six-element set. Indeed, if \(t_v(u)=u+\omega(v,u)v\), then

\[
q(t_vu)=q(u)+(q(v)+1)\omega(v,u).
\tag{4}
\]

For any nonzero \(v\), precisely two of the six odd forms have \(q(v)=0\), and they are exchanged; the other four are fixed. This can be checked for \(v=e_1\) and then follows for every \(v\) by symplectic transitivity. Primitivity ensures that an integral vanishing vector stays nonzero modulo two. A unit transvection and its inverse have the same reduction. Consequently \(\overline Q\) acts by an even permutation.

Suppose instead that \(\operatorname{char}_Q=\Phi_{12}\). Cayley–Hamilton gives

\[
Q^4-Q^2+I=0,\qquad Q^6=-I.
\tag{5}
\]

Modulo two the characteristic polynomial is \((x^2+x+1)^2\). Its eigenvalues have order three, and (5) bounds the order of \(\overline Q\) by six. Therefore that order is either three or six.

Order three is impossible. If \(Q^3=I+2A\) with \(A\) integral, then

\[
(I+2A)^2=-I
\quad\Longrightarrow\quad
I+2(A+A^2)=0,
\tag{6}
\]

contradicting reduction modulo two. Hence \(\overline Q\) has order six. By faithfulness, its permutation on (3) also has order six. Every permutation of six letters of order six has cycle type \(6\) or \(3+2+1\), both odd. This contradicts the even parity already proved and establishes (1).

Every braid-transported conifold monodromy remains a primitive unit transvection, so (1) applies directly to every transported four-conifold block in the ten-puncture family.

## The exact mod two image

Use the standard coordinates \((x_1,x_2,y_1,y_2)\). All nine vanishing vectors of the [ten-puncture tuple](period-mum-content-counterfamily.md#the-nine-conifold-factorization) satisfy

\[
q_*(v)=1,\qquad
q_*(x_1,x_2,y_1,y_2)
=x_1y_1+x_2y_2+x_1+y_1+y_2.
\tag{7}
\]

This refinement has Arf invariant one and is label \(3\) in the zero-based ordering (3). Equation (4) shows that every generator fixes it. The MUM generator is the inverse product of those generators, so the full reduction lies in its stabilizer.

The following table gives the transposition associated with each factor, using labels \(0,\ldots,5\) from (3). Here \(u=b_n+w\) and \(c=2b_n+w\).

| Parity of \(n\) | \(a_n\) | \(w\) | \(u\) | \(c\) | \(d\) | \(r\) | \(s\) | \(r+s\) | \(2r+s\) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Even | \(01\) | \(15\) | \(05\) | \(15\) | \(25\) | \(04\) | \(45\) | \(05\) | \(45\) |
| Odd | \(45\) | \(15\) | \(14\) | \(15\) | \(25\) | \(04\) | \(45\) | \(05\) | \(45\) |

In each row these edges connect exactly the five vertices \(0,1,2,4,5\). Transpositions along a connected graph generate the full symmetric group on its vertices. The six-form action is faithful, so

\[
\boxed{\overline{\Gamma_n}^{\,(2)}
=\operatorname{Stab}(q_*)\cong S_5
\qquad\text{for every }n.}
\tag{8}
\]

In particular, every transported conifold vector remains anisotropic for the same odd quadratic refinement. This is an invariant of all transported vectors, not merely the displayed nine vectors.

## Why mod two permits order ten

If \(Q\) has characteristic polynomial \(\Phi_{10}\), its mod-two characteristic polynomial is

\[
\Phi_5(x)=x^4+x^3+x^2+x+1.
\tag{9}
\]

Its action on the six odd forms has order five, hence is a five-cycle fixing one form. This is compatible with (8).

There is already such a residual product in the untransported tuple for every \(n\). The block \((u,c,d,r)\) has characteristic polynomial

\[
x^4-(n^2-3n-3)x^3
+(2n^2-6n-7)x^2
-(n^2-3n-3)x+1.
\tag{10}
\]

Since \(n^2-3n\) is even, reduction of (10) is exactly (9), independently of \(n\). Its integral polynomial equals \(\Phi_{10}\) only at \(n=4\); the point here is that modulo two there is no exclusion of an order-ten four-block for arbitrarily large \(n\).

More generally, four transpositions whose product is a five-cycle form a tree on its five moved vertices. Thus a four-transvection product with polynomial \(\Phi_{10}\) automatically fixes one common odd refinement modulo two. The refinement (7) is compatible with this necessary condition.

## Full mod three image

The mod-three image is

\[
\boxed{\overline{\Gamma_n}^{\,(3)}
=\operatorname{Sp}_4(\mathbf F_3)
\qquad\text{for every }n.}
\tag{11}
\]

Modulo three, \(w=e_2\), while \(r,d\) equal \(f_1,f_2\). The group also contains \(\tau_b\), recovered from the three-factor prefix identity. Since \(a=e_1+ne_2\) and \(b=e_1-ne_2\) pair trivially,

\[
\tau_a\tau_b\,\tau_{e_2}^{-2n^2}
=\tau_{e_1}^{\,2}
\qquad\text{over }\mathbf F_3.
\tag{12}
\]

Squaring the right-hand side recovers \(\tau_{e_1}\), since this transvection has order three. The image therefore contains the two standard block groups

\[
\operatorname{SL}(\langle e_1,f_1\rangle)
\times
\operatorname{SL}(\langle e_2,f_2\rangle).
\tag{13}
\]

It additionally contains \(\tau_{f_1+e_2}\), since \(r+s\equiv f_1+e_2\). The block group has three orbits on nonzero vectors: only the first component nonzero, only the second nonzero, or both nonzero. The extra transvection joins the first orbit to the third through

\[
e_1\longmapsto e_1-f_1-e_2,
\]

and joins the second to the third through

\[
f_2\longmapsto f_1+e_2+f_2.
\]

Hence the group acts transitively on all eighty nonzero vectors. Conjugating one of its transvections supplies \(\tau_v\) for every nonzero \(v\); taking squares supplies the other nonzero scalar coefficient. Symplectic transvections generate the symplectic group, proving (11).

Consequently the mod-three group and the orbit of an individual transported vanishing vector impose no further restriction beyond nonzeroness. Correlations among four transported vectors in one geometric braid block are not determined by (11).

## Verification and consequence

The [new arithmetic certificate](period-four-cluster-parity.py) checks the six-form action, the two mod-two factor tables, the five-cycle block, and transitivity of the actual tuple modulo three for all three residue classes of \(n\). It also enumerates the six-letter permutations of order six and verifies their odd parity. It does not rerun the preceding cluster certificate.

    uv run --no-project python research/calabi-yau-threefold-deformation-finiteness/work/period-four-cluster-parity.py

The new exclusion removes \(\Phi_{12}\) from every integral four-conifold cluster, independently of marking and parameter. These congruence tests do not exclude \(\Phi_{10}\); the actual braid block and the explicit integral example are instead excluded as CY-type variations by the separate [Hodge argument](period-actual-finite-cluster.md#hodge-exclusion).
