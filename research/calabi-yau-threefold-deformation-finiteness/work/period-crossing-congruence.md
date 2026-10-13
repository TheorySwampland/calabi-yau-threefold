# A congruence obstruction for every branch away from the mixed node

Date: 2026-10-14. Status: a derived invariant theorem for the constant six-puncture representation in [the crossing construction](period-crossing-building.md), allowing arbitrary internal braids. In every further stable degeneration compatible with polarized component limits, all components except possibly the one carrying the mixed original puncture have zero outer Higgs arrow. Four explicit configurations remain for that component. This does not yet exclude all further degeneration of the constant side.

## Group invariant

Keep the product-one tuple

\[
(W,D,S,U,V,Q),\qquad Q=(WDSUV)^{-1},
\]

and its image \(H=\langle W,D,S,U,V\rangle\subset\operatorname{Sp}_4(\mathbf Z)\). In the basis \((e_1,e_2,f_1,f_2)\), write vectors as \((x,y,z,t)^t\). The five conifold vectors are

\[
w=(0,1,3,0)^t,\quad d=(0,0,0,1)^t,\quad
s=(-3,1,0,0)^t,\quad r+s=(-3,1,1,0)^t,\quad
2r+s=(-3,1,2,0)^t.
\tag{1}
\]

Their integral span is

\[
\Lambda=3\mathbf Ze_1+\mathbf Ze_2+\mathbf Zf_1+\mathbf Zf_2,
\qquad [\mathbf Z^4:\Lambda]=3.
\tag{2}
\]

Every generator and its inverse preserves \(\Lambda\). Consequently any conifold vector transported by an arbitrary word in \(H\) still lies in \(\Lambda\).

There is a second invariant, over \(\mathbf F_2\):

\[
q(x,y,z,t)=xz+yt+x+z+t.
\tag{3}
\]

Its polar bilinear form is the reduction of \(J\). A transvection satisfies

\[
q(\tau_v a)-q(a)=\omega(v,a)\bigl(q(v)+1\bigr)
\quad\text{in }\mathbf F_2.
\tag{4}
\]

All five vectors in (1) have \(q(v)=1\). Thus the whole reduction of \(H\) preserves \(q\). The five nonzero isotropic vectors of (3) are

\[
(0,0,1,1),\quad(0,1,0,0),\quad(0,1,0,1),\quad
(1,0,0,1),\quad(1,0,1,1).
\tag{5}
\]

They span \(\mathbf F_2^4\), with their sum as their unique linear relation. Therefore the standard representation of \(H\) modulo two is the quotient of its permutation representation on these five vectors by the trivial line. Listing the cycle partitions of five gives, for every \(h\in H\),

\[
\boxed{\chi_h(X)\bmod2\in
\{X^4+1,\ X^4+X^3+X+1,\ X^4+X^3+X^2+X+1\}.}
\tag{6}
\]

In particular,

\[
\chi_h(X)\ne\Phi_3(X)^2,
\tag{7}
\]

because the latter reduces to \(X^4+X^2+1\).

## Unit-modulus spectrum forces an eigenvalue one

In fact every \(h\in H\) satisfies

\[
9\mid\det(h-I).
\tag{8}
\]

Here is a direct entrywise proof. For a generator \(\tau_v^{\pm1}\), the first row and third column of \(\tau_v^{\pm1}-I\) are divisible by three, and its \((1,3)\) entry is divisible by nine, since \(3\mid v_1\). These conditions are closed under multiplying \(I+A\) and \(I+B\): in the intersection entry of \(A+B+AB\), every summand of \(AB\) is divisible by nine. They therefore hold for all words in the generators and their inverses. Divide the first row of \(h-I\) by three; its third column remains divisible by three, so dividing that column by three proves (8).

Suppose now that every eigenvalue of \(h\) has absolute value one and that none equals one. Since \(h\) is real symplectic, write its eigenvalues as two reciprocal pairs and set

\[
a=2-2\cos\theta_1,\qquad b=2-2\cos\theta_2,
\qquad 0<a,b\le4.
\]

Then

\[
\det(h-I)=ab\le16,
\qquad a+b=4-\operatorname{tr}h\in\mathbf Z.
\]

Equation (8) forces \(ab=9\). Since both factors are at most four,

\[
6\le a+b\le4+\frac94=\frac{25}4.
\]

Thus \(a+b=6\), and \(a=b=3\). Both reciprocal pairs are the roots of \(X^2+X+1\), contradicting (7). We have proved the intrinsic statement

\[
\boxed{h\in H,\quad |\operatorname{Spec}h|=1
\quad\Longrightarrow\quad\det(h-I)=0.}
\tag{9}
\]

No semisimplicity or finite-order assumption on \(h\) is used. The statement is preserved under all choices of internal marking, because every transported element remains in \(H\) up to an overall conjugation.

## Four-conifold branch

Let a simple curve on the six-punctured sphere separate four original conifold punctures from the mixed puncture \(Q\) and the remaining conifold. After arbitrary internal braids, write its conifold-side monodromy as

\[
B=\tau_{v_1}\tau_{v_2}\tau_{v_3}\tau_{v_4},
\qquad v_i\in\Lambda.
\]

If its spectrum lies on the unit circle, (9) gives \(\det(B-I)=0\). The four-transvection determinant identity gives

\[
\det(B-I)=\det(v_1\ v_2\ v_3\ v_4)^2.
\tag{10}
\]

Hence the four vectors are dependent. Their common symplectic orthogonal contains a nonzero vector, fixed by the entire branch group. A branch with only two or three original conifold punctures has the same fixed-vector conclusion without a spectral assumption.

This proof allows arbitrary independent transport words for the peripheral vectors, provided they come from the same representation image, and in particular allows parameter-dependent internal braids. It is not an enumeration of braid words.

## Stable-tree consequence

Consider a sequence of marked six-punctured curves with representations obtained from the fixed tuple by arbitrary internal changes of marking. Suppose independently normalized polarized CY-type component limits exist, as in [component compactness](period-component-energy.md#independently-normalized-component-limit). Root the stable dual tree at the component containing the original \(Q\)-puncture.

Every edge directed away from the root cuts off a subtree with only original conifold punctures. It contains \(k\) of the five such punctures, with

\[
2\le k\le4.
\tag{11}
\]

For either side of a node, a connected stable genus-zero subtree must contain at least two original marked points: summing the condition of at least three special points on each component proves this immediately. The side containing \(Q\) thus contains at least one original conifold, giving the upper bound in (11).

The shrinking boundary has unit-modulus spectrum eventually. One way to justify this assertion without retaining an integral basis in the limit is to use convergence of the normalized node matrix. Its characteristic coefficients are bounded integers and become constant after a subsequence; the limiting polarized puncture monodromy has unit-modulus eigenvalues. The boundary characteristic polynomial is therefore the same unit-modulus polynomial on that subsequence.

For \(k\le3\), the full branch group fixes a nonzero vector. For \(k=4\), (10) gives the same conclusion. Every component in the branch has a subgroup of that branch group up to conjugation. Existence of a fixed vector is closed under convergence of a finite generating tuple: normalize common fixed vectors to Euclidean length one and take a convergent subsequence. Thus every limiting component away from the root has a fixed vector.

By the [fixed-vector lemma](period-component-energy.md#fixed-vector-lemma), its outer Higgs arrow vanishes. Hence

\[
\boxed{\text{All outer Higgs energy of the further stable limit, if nonzero,
must occur on the component carrying }Q.}
\tag{12}
\]

This includes further splitting inside any branch and arbitrary node twists. The argument does not assert that the component carrying \(Q\) has a fixed vector.

## Restriction on the remaining component

Suppose the \(Q\)-component has a nonzero outer Higgs arrow. Its semisimple limiting representation then has no invariant vector. Let \(r\) count the original conifold punctures retained on it, and let \(k_1,\ldots,k_b\) count the original conifold punctures in its branches. Then

\[
r+\sum_i k_i=5,\qquad k_i\ge2.
\]

The ranks of the local monodromy displacements on the root are at most three at \(Q\), one at a retained conifold, and \(k_i\) at the \(i\)-th branch node. Rank cannot increase in the normalized limit. Consequently their sum is at most eight. On the other hand, the parabolic Euler formula for a semisimple rank-four representation with no invariant vector gives

\[
\dim H^1_{\mathrm{par}}=\sum_p\operatorname{rank}(T_p-I)-8\ge0.
\]

Every rank bound must therefore be an equality, and

\[
H^1_{\mathrm{par}}=0.
\tag{13}
\]

A branch with \(k_i=4\) is impossible in this situation: (9) bounds its node rank by three. Excluding the case of no further degeneration, the only remaining distributions are

| Retained conifold count \(r\) | Branch count \((k_i)\) | Special-point count on the root |
| ---: | --- | ---: |
| \(3\) | \((2)\) | \(5\) |
| \(2\) | \((3)\) | \(4\) |
| \(1\) | \((2,2)\) | \(4\) |
| \(0\) | \((2,3)\) | \(3\) |

In every surviving case the mixed original puncture retains rank three, each original conifold retains rank one, and a node cutting off \(k_i\) conifolds has rank exactly \(k_i\). The vanishing (13) may help constrain the middle intersection-Higgs complex. It does not automatically make the logarithmic middle arrow an isomorphism at the new nodes, nor does a kernel element for the whole group automatically belong to this component subgroup.

## An actual braid giving an orthogonal pair

The invariant lattice and quadratic form do allow independent orthogonal transported conifold vectors. This occurs in a genuine braid of the five conifold punctures while the \(Q\)-puncture stays fixed.

Use the Hurwitz convention \(H_i:(X,Y)\mapsto(Y,Y^{-1}XY)\). The product of the last four conifold matrices is

\[
L=DSUV=DR^{-1},\qquad [D,R]=I.
\]

Let \(Z=(H_2H_3H_4)^4\), with moves read chronologically. This full twist on the last four strands simultaneously conjugates those four matrices by \(L^{-1}\). Hence \(Z^{-9}\) conjugates them by \(L^9\), leaving \(W\) and \(Q\) unchanged. In particular

\[
s'=L^9s=s-9d-27r,
\qquad\omega(w,s')=9-9=0.
\tag{14}
\]

The vectors \(w,s'\) are independent. Apply \(H_2\) once more to put them first. The five vectors become exactly

\[
\boxed{(w,\ s-9d-27r,\ -s+10d+27r,\ s-9d-26r,\ s-9d-25r).}
\tag{15}
\]

Equivalently, an explicit word is \((H_4^{-1}H_3^{-1}H_2^{-1})^{36}H_2\). The first pair then has product

\[
B=I+N_w+N_{s'},\qquad
\operatorname{rank}(B-I)=2,\qquad(B-I)^2=0.
\tag{16}
\]

Thus an arithmetic exclusion of all such pairs would be false. Their orientation supplies a different obstruction. With the fixed polarization \(S=-J\),

\[
S(x,(N_w+N_{s'})x)=\omega(w,x)^2+\omega(s',x)^2.
\tag{17}
\]

It is positive definite on the primitive quotient. The [rank-two CY nilpotent criterion](period-node-sign.md#nilpotent-criterion) requires a negative-definite primitive form: the primitive Hodge types are \((3,1)+(1,3)\). The retained component sees node monodromy \(B\); the detached two-conifold branch sees \(B^{-1}\). Therefore (16) has the wrong sign on the component carrying \(Q\).

This sign obstruction survives independent symplectic normalization whenever the limiting node retains rank two. Indeed, \(-J(B-I)\) is positive semidefinite, this condition is closed under real symplectic conjugation and matrix convergence, and rank two makes the limiting primitive form positive definite. Equation (13) forces exactly that rank retention if this node is adjacent to a root component with positive outer energy. Consequently a two-conifold branch formed by an independent orthogonal positive pair cannot be adjacent to such an energy-carrying root, even though the braid in (15) is topologically and integrally valid.

This does not eliminate finite-order pair nodes, for example the original pair \((W,D)\), whose product has order six. Nor does the rank of \(B-I\) alone control loss of the nilpotent part at an eigenvalue different from one.

## Verification

The [exact certificate](period-crossing-congruence.py) checks preservation of (2) and (3), the five isotropic vectors and their relation, and the three possible characteristic polynomials modulo two by all cycle types of five-letter permutations. As an independent algebraic identity useful for subsequent analysis, it also checks

\[
\begin{aligned}
\det(Q\tau_v-I)&=x^2,\\
\operatorname{tr}(Q\tau_v)&=3-x^2+(t-3x)^2-(t-3x)y+y^2
\end{aligned}
\tag{18}
\]

for \(v=(x,y,z,t)^t\). Finally it executes the 109 adjacent Hurwitz moves in (15), verifies that the full product is unchanged, and checks the rank, square-zero identity, and positive primitive form of (16). Run with

```sh
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/period-crossing-congruence.py
```
