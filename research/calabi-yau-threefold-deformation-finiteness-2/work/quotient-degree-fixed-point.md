# An actual obstruction to tensor-orbit fixed-point selection

Date: 2026-10-28. Status: explicit compact counterexample to a proposed selection step, with a general centralizer lemma, awaiting independent review. This is not an unbounded quotient-degree example.

## Result

For a strict projective Calabi–Yau threefold \(Y\), write

\[
V=N^1(Y)_{\mathbf R},\qquad
F(D)=D^3,\qquad c(D)=c_2(Y)D,
\qquad
\mathscr T_Y=\operatorname{Stab}_{\operatorname{GL}(V)}(F,c).
\tag{1}
\]

There is an actual smooth projective \(Y\), an actual free action \(G\simeq\mathbf Z/4\), and an integral ample class \(L\) such that

\[
\begin{gathered}
\dim V^G=2,\qquad
c(D)>0\quad\text{for every }0\ne D\in\operatorname{Nef}(Y),\\
\mathscr T_Y(\mathbf R)=\mathfrak S_4,
\qquad
\bigl(\mathscr T_Y(\mathbf R)\cdot L\bigr)\cap V^G=\varnothing.
\end{gathered}
\tag{2}
\]

Thus even a compact full real tensor group, an actual free action, and strict Chern positivity on the nef cone do not produce an invariant class in the real tensor orbit of a supplied ample class. The obstruction persists after actual automorphism conjugacy of the action. It occurs with trivial algebraic unipotent radical.

The quotient in this example nevertheless has an explicit ample line bundle of cube \(12\). The conclusion concerns the extra requirement of staying in one tensor orbit. It does not obstruct bounded invariant selection or the broader quotient-finiteness argument.

## What the centralizer argument proves

Suppose a finite group \(G\le\operatorname{Aut}(Y)\) has \(W=V^G\) of dimension two, containing an ample class \(H\), and suppose \(c|_W\ne0\). The latter follows from \(c\ne0\) for a Calabi–Yau threefold, using the nonnegativity of \(c_2\) on the nef cone and the fact that an ample class is interior.

**Proposition.** The real group \(Z_{\mathscr T_Y(\mathbf R)}(G)\) is compact. Its restriction to \(W\) has order at most two.

**Proof.** An element of the centralizer preserves \(W\), its binary cubic \(F_W\), and the nonzero linear form \(c_W\). Choose coordinates with \(c_W(x,y)=y\). Every linear transformation preserving \(c_W\) acts on \(y=1\) as

\[
x\longmapsto ax+b,\qquad a\in\mathbf R^*.
\tag{3}
\]

Put \(f(x)=F_W(x,1)\). This polynomial is nonconstant. Otherwise \(F_W\) would be a multiple of \(y^3\), whose polar form has rank at most one. The Hodge index theorem instead gives signature \((1,1)\) on \(W\) for the polar form at \(H\).

The affine stabilizer of a nonconstant real polynomial of degree at most three has at most two elements. Its leading coefficient gives \(a^{\deg f}=1\); when the degree is odd, \(a=1\) and comparison of the next coefficient gives \(b=0\). In degree two the only additional possibility is reflection about the quadratic's center. Hence the restriction image is finite of order at most two.

The restriction kernel fixes \(H\). Every cubic-preserving linear map fixing \(H\) preserves the positive-definite Hodge form

\[
Q_H(u,v)=
\frac{2(H^2u)(H^2v)}{H^3}-Huv.
\tag{4}
\]

The kernel is therefore a closed subgroup of \(\operatorname O(Q_H)\), hence compact. The centralizer is a finite union of its cosets. ∎

This proof concerns the centralizer. In particular it shows

\[
Z_{R_u(\mathscr T_Y)(\mathbf R)}(G)=\{1\},
\qquad
\operatorname{Lie}(R_u(\mathscr T_Y))^G=0,
\tag{5}
\]

because a compact group contains no nontrivial real unipotent element. Equation (5) is not a proof that the entire algebraic unipotent radical vanishes. Passing from this proposition to a reductive symmetric-space construction would therefore require an additional justification. The explicit example below avoids that issue completely: its entire tensor group is finite.

## Actual free action

Let \(P=(\mathbf P^1)^4\), and let \(H_i\) be the hyperplane class from its \(i\)-th factor. Put

\[
A(x_0:x_1)=(x_0:-x_1),\qquad
g=(\operatorname{Id},A,\operatorname{Id},A)\circ(12)(34).
\tag{6}
\]

Then \(g\) has order four and

\[
g^2=(A,A,A,A).
\tag{7}
\]

[Bini–Favale–Neves–Pignatelli, *New examples of Calabi–Yau threefolds and genus zero surfaces*, arXiv:1211.2390v2, §4.1, equation (1), and Corollary 4.2](https://arxiv.org/pdf/1211.2390v2), construct a linear system of \(g\)-invariant anticanonical divisors whose general member is smooth and avoids the fixed locus of a larger group containing \(g\). Choose such a member

\[
Y\in|\mathcal O_P(2,2,2,2)|,
\qquad G=\langle g\rangle.
\tag{8}
\]

The cited construction proves freeness and smoothness. Adjunction gives \(K_Y\simeq\mathcal O_Y\); Lefschetz gives simple connectedness and

\[
\operatorname{Pic}(Y)=\bigoplus_{i=1}^4\mathbf ZH_i.
\tag{9}
\]

The usual hypersurface sequence on \(P\) also gives \(H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0\). Thus \(Y\) is in the exact class of the problem. The numerical action of \(G\) is the order-two permutation \((12)(34)\), and

\[
W=V^G=
\mathbf R(H_1+H_2)\oplus\mathbf R(H_3+H_4).
\tag{10}
\]

The actual group is \(\mathbf Z/4\); only its action on divisor classes has order two. The quotient \(X=Y/G\) is smooth and strict Calabi–Yau, and \(\rho(X)=2\). The same quotient Hodge numbers \((2,18)\) are recorded in the cited paper's §3.

## Cubic and strict Chern positivity

On \(Y\), one has \(H_i^2=0\) and \(H_iH_jH_k=2\) for pairwise distinct indices. Consequently

\[
F(x)=12\sum_{i<j<k}x_ix_jx_k=12e_3(x),
\qquad
c(x)=24\sum_i x_i=24e_1(x).
\tag{11}
\]

For the second formula, the hypersurface tangent sequence gives

\[
c_2(Y)=c_2(P)|_Y
=4\sum_{i<j}H_iH_j|_Y,
\tag{12}
\]

which pairs to \(24\) with each \(H_k\).

Strict positivity of \(c\) on the actual nef cone needs no description of that cone. Every \(H_i\) is nef. If \(D=\sum x_iH_i\) is nef, all mixed intersections \(DH_iH_j\) are nonnegative, and

\[
DH_iH_j=2(x_k+x_l),
\qquad \{i,j,k,l\}=\{1,2,3,4\}.
\tag{13}
\]

If \(c(D)=4\sum_{i<j}DH_iH_j=0\), all six terms vanish. Equation (13) then makes all six pair sums of the \(x_i\) zero, which forces \(D=0\). Hence

\[
c(D)>0\quad\text{for every }0\ne D\in\operatorname{Nef}(Y).
\tag{14}
\]

This argument applies to every smooth tetraquadric, including the invariant family (8), and does not require any generic count of exceptional curves. It places the example in the Chern-positive sector, independently of the finite-action null-cone mechanism.

## The full real tensor group is finite

**Lemma.** The full group in (1) for this \(Y\) is

\[
\mathscr T_Y(\mathbf R)=\mathfrak S_4,
\tag{15}
\]

acting by coordinate permutations.

**Proof.** The singular locus of the affine cubic \(e_3=0\) is precisely the union of the four coordinate lines. To verify this, first suppose some coordinate is zero, say \(x_4=0\). Three gradient equations give

\[
x_2x_3=x_1x_3=x_1x_2=0,
\tag{16}
\]

so at most one remaining coordinate is nonzero. If all coordinates are nonzero, Euler's homogeneous identity implies \(e_3=0\). Writing \(e_3=(\prod x_i)\sum x_i^{-1}\), its \(i\)-th derivative at such a point is \(-\prod x_j/x_i^2\), which is nonzero. This excludes the other case.

Every invertible linear map preserving \(F\) must therefore permute the four coordinate lines. It is a monomial matrix, say \(Te_i=\lambda_i e_{\sigma(i)}\). Preservation of \(c=24e_1\) forces \(\lambda_i=1\) for every \(i\). Conversely every coordinate permutation preserves both tensors. ∎

This proves finiteness of the whole real algebraic tensor group, not just of its integral points. Its algebraic unipotent radical is trivial, and its maximal compact subgroup is the whole group. The centralizer of the numerical action of \(G\) is the order-eight centralizer of \((12)(34)\) in \(\mathfrak S_4\).

## Failure of orbit selection

Take the integral ample class

\[
L=H_1+2H_2+3H_3+4H_4.
\tag{17}
\]

Its full real tensor orbit is the set of the \(24\) permutations of its four distinct coefficients. Every \(G\)-fixed vector instead has the shape

\[
(a,a,b,b).
\tag{18}
\]

The two sets are disjoint, proving (2). Any actual automorphism of \(Y\) acts numerically through (15). Conjugating \(G\) by such an automorphism merely changes its numerical generator to another double transposition. No vector with four distinct coordinates is fixed by a double transposition. Thus actual automorphism conjugacy does not repair the orbit-selection assertion.

In this example the homogeneous space obtained by dividing \(\mathscr T_Y(\mathbf R)\) by its maximal compact subgroup is a point, so it certainly has a \(G\)-fixed point. The ample-class orbit is instead

\[
\mathscr T_Y(\mathbf R)/\operatorname{Stab}_{\mathscr T_Y}(L)
=\mathfrak S_4/\{1\},
\tag{19}
\]

a discrete set with no \(G\)-fixed point. Replacing the stabilizer of a class by a maximal compact subgroup has erased precisely the obstruction. A fixed point of that quotient space has no invariant lift to this class orbit. No question about geodesic completeness or convexity can remedy (19).

The counterexample is specifically about a full tensor-group orbit. In fact

\[
L^3=600,\qquad c(L)=240,
\tag{20}
\]

and the invariant ample vectors (18) with the same two values exist: they satisfy \(a+b=5\), \(ab=5\), hence \(a,b=(5\pm\sqrt5)/2\). Preserving these two values for one class is a weaker condition than belonging to its orbit under the group preserving the tensors on all of \(V\).

## A small quotient polarization remains available

The integral class

\[
H=H_1+H_2+H_3+H_4,
\qquad H^3=48,
\tag{21}
\]

is ample and \(G\)-invariant. The factor permutation and the standard order-two lift of \(A\) in (6) give a lift of \(g\) to \(\mathcal O_P(1,1,1,1)\) whose fourth power is the identity. This supplies a \(G\)-linearization. Its restriction descends along the free quotient \(q:Y\to X\) to an ample line bundle \(B\), with

\[
q^*B=\mathcal O_Y(H),\qquad
B^3=\frac{48}{4}=12.
\tag{22}
\]

Hence \(\eta(X)\le12\). The example establishes a failure of the proposed Cartan-to-tensor-orbit inference while admitting an explicit small selector. It supplies no sequence of escaping exceptional degrees or adjacent discriminants. Bounded quotient selection can proceed by geometric mechanisms that do not impose preservation of the supplied polarization's full tensor orbit.
