# An irreducible carrier controls the integral lattice

Date: 2026-10-16. Batch 34. Status: an elementary compactness and retention lemma for integral operators in a common bounded frame containing an absolutely irreducible carrier. It strengthens the fixed polynomial-relation argument: ranks, Jordan blocks, and real symplectic conjugacy type of every bounded transported integral operator are retained. No assertion about frames separated by an infinite-order collar is made.

## Bounded integral basis

Let \(V=\mathbf R^d\) have a fixed Euclidean norm and volume form. Let \(\Lambda_j\subset V\) be lattices of covolume one. Suppose there are a fixed finite number of endomorphisms

\[
W_{1,j},\ldots,W_{m,j}\in\operatorname{End}(V)
\]

such that

\[
W_{i,j}\Lambda_j\subseteq\Lambda_j,
\qquad \|W_{i,j}\|\le C,
\qquad
\operatorname{span}_{\mathbf R}\{W_{i,j}\}
=\operatorname{End}(V).
\tag{1}
\]

Then \(\Lambda_j\) has a basis whose basis matrix and inverse are bounded independently of \(j\).

Here is a direct proof. A covolume-one lattice has a nonzero vector of uniformly bounded length. Indeed, take a Euclidean ball of volume greater than one; two of its points have the same image in \(V/\Lambda_j\), by integration over a fundamental domain. Their nonzero difference is a lattice vector of uniformly bounded length. Choose a shortest nonzero vector \(u_j\), so

\[
0<\|u_j\|\le C_d.
\tag{2}
\]

The vectors \(W_{i,j}u_j\) span \(V\), by the last condition in (1). Select \(d\) independent ones, and write their columns as a matrix \(M_j\). They lie in \(\Lambda_j\) and have uniformly bounded lengths. Their span over \(\mathbf Z\) is a sublattice \(\Lambda'_j\) of finite index

\[
D_j=[\Lambda_j:\Lambda'_j]=|\det M_j|\in\mathbf Z_{>0}.
\tag{3}
\]

The determinant bound on bounded columns gives \(1\le D_j\le D_0\). The matrices \(M_j\) and \(M_j^{-1}\) are both bounded. The same argument also gives a uniform lower bound for \(\|u_j\|\), since

\[
1\le |\det M_j|\le C'\|u_j\|^d.
\tag{4}
\]

The finite quotient \(\Lambda_j/\Lambda'_j\) has order \(D_j\), so multiplication by \(D_j\) kills it. In the coordinates supplied by \(M_j\),

\[
\mathbf Z^d\subseteq M_j^{-1}\Lambda_j
\subseteq D_j^{-1}\mathbf Z^d.
\tag{5}
\]

For each integer \(1\le D\le D_0\), there are only finitely many intermediate groups in (5), because they correspond to subgroups of the finite group \(D^{-1}\mathbf Z^d/\mathbf Z^d\). Choose one lattice basis for each of these finitely many possibilities. Their basis matrices and inverses form a finite set. Multiplication by \(M_j\) now supplies a uniformly bounded basis matrix \(P_j\) for \(\Lambda_j\), with uniformly bounded inverse. This proves the claim without a compactness theorem for a lattice quotient.

The argument requires a bounded family spanning the full matrix algebra. A mere nonzero determinant of a single subgroup element, or a bounded reducible component representation, does not supply this hypothesis.

## Rank and Jordan retention

Suppose in addition that a finite family of operators \(A_{1,j},\ldots,A_{r,j}\) preserves \(\Lambda_j\), is bounded, and converges in the original real frame. In the bases just constructed,

\[
\widetilde A_{a,j}=P_j^{-1}A_{a,j}P_j
\in\operatorname{Mat}_d(\mathbf Z)
\tag{6}
\]

has uniformly bounded entries. After a subsequence, each matrix in (6) is constant. Also pass to a subsequence with \(P_j\to P_\infty\in\operatorname{GL}_d(\mathbf R)\); bounded inverses keep the limit invertible. Hence

\[
A_{a,j}=P_j\widetilde A_aP_j^{-1}
\longrightarrow
P_\infty\widetilde A_aP_\infty^{-1}.
\tag{7}
\]

Every operator and its limit have the same real conjugacy class. In particular, for every fixed polynomial \(p\), all ranks

\[
\operatorname{rank}p(A_{a,j})
\]

agree with the limiting rank after discarding finitely many terms. All eigenvalue Jordan blocks are retained. This conclusion is stronger than merely transferring a polynomial equation that happens to vanish in the limit.

For a symplectic application, assume \(d=4\), the lattices are integral and unimodular for a fixed alternating form \(\omega\), and the normalizations lie in \(\operatorname{Sp}_4(\mathbf R)\). In the bounded integral bases, the Gram matrices

\[
P_j^tJP_j
\tag{8}
\]

are bounded integral unimodular alternating matrices. A subsequence makes them one fixed matrix \(J_0\). Choose a fixed integral change of basis taking \(J_0\) to \(J\). This turns the bounded bases into bounded real symplectic bases. Consequently (7) is then conjugacy by real symplectic matrices, and the real primitive signs of nilpotent operators are retained as well.

The basis change does not assert that a particular original lattice basis remains bounded. It supplies another integral basis of the transported lattice; that is exactly what is needed for bounded integral operators to become a finite set.

## Application to a carrier and a finite cluster

Let a normalized component representation tend to an absolutely irreducible rank-four real representation. Choose sixteen words in its generators whose limiting matrices form a basis of \(\operatorname{End}(\mathbf R^4)\). This is possible because absolute irreducibility makes the real matrix algebra full. The corresponding actual word matrices are bounded and remain a basis for sufficiently large \(j\).

The transported original lattice is unimodular and is preserved by all these words. Thus (1) holds. Every additional integral operator that is bounded in this same frame satisfies the retention conclusion.

In particular, this applies to all peripheral operators on components joined to the carrier through actual finite-order nodes. The [finite-neck image theorem](period-finite-neck-image.md#bounded-relative-normalization) compares the component frames across those nodes, so all these matrices are simultaneously bounded. Their full Jordan types and real nilpotent signs therefore agree with their pure component limits.

It also applies to operators carried by other loops, provided their matrices are independently shown to be bounded in the carrier frame. Membership in the full integral monodromy group alone is insufficient: an arbitrarily long word need not be bounded. Across an infinite-order collar the required comparison is not supplied by this lemma.

## Exclusion of a one-conifold MUM child at a finite root

Suppose a zero-outer component is in the same finite cluster as an absolutely irreducible carrier. It cannot have a child containing the original MUM and exactly one original conifold, once \(n\) is large.

The [exact short-pair calculation](period-global-tc3-budget.md#a-short-mum-conifold-product) says that every quasi-unipotent such product \(T\tau_v\), for \(n\ge3\), is unipotent and has displacement rank at least two: it is either regular MUM of rank three or square-zero of rank two with indefinite primitive form. Its inverse has the same ranks. The current retention lemma forces that actual rank to persist on the root component.

On a pure zero-outer CY component, the outer real plane is unitary and the only possible unipotent part lies in its two-dimensional middle factor. Thus every unipotent peripheral displacement has rank at most one. This contradicts the retained rank of the child node. The argument does not depend on how the remaining conifolds on the root side are distributed among its other branches.

## The finite six-conifold root

Here is a specific consequence for the finite-boundary six-conifold carrier under consideration. Write

\[
w=e_2+3f_1,\qquad d=f_2,\qquad
K=\tau_w\tau_d.
\tag{9}
\]

The symplectic plane \(F=\operatorname{span}(w,d)\) has \(\omega(w,d)=1\), and \(K\) is identity on \(E=F^\perp\). On \(F\),

\[
K_F=\begin{pmatrix}0&1\\-1&1\end{pmatrix},
\qquad K^6=I.
\tag{10}
\]

Suppose the finite \(K\)-edge joins the absolutely irreducible carrier to a zero-outer component with exact tuple

\[
(K,C,L),\qquad C=\tau_v,\qquad L=(KC)^{-1},
\tag{11}
\]

where \(C\) is an original positive primitive conifold. Assume the matched top character at this edge is one, as in the six-conifold carrier's Hodge profile. The zero-outer component has outer real plane \(E=\ker(K-I)\) in its pure limit. Its conifold acts trivially on that plane. By the preceding lattice argument this relation holds for the actual bounded operators too. Equivalently, the integral operator

\[
(C-I)(K^2-K+I)
\tag{12}
\]

has zero limit, and retention forces it to be zero. The polynomial \(K^2-K+I\) is exactly the projector onto \(E\). Thus the actual vector satisfies

\[
v\in F,
\qquad v=yw+td,
\qquad y,t\in\mathbf Z,
\qquad\gcd(y,t)=1.
\tag{13}
\]

The integrality assertion uses that \(w,d\) form a unimodular symplectic summand of the original lattice. The trace of the nontrivial block of \(KC\) is

\[
\operatorname{tr}(KC|_F)=1-q(y,t),
\qquad q(y,t)=y^2-yt+t^2.
\tag{14}
\]

Quasi-unipotence gives \(0\le q\le3\). The positive primitive integral possibilities are \(q=1\) and \(q=3\); the norm-two value is absent. Powers of \(K\), together with sign reversal of \(v\), reduce them to

\[
v=w\quad\text{or}\quad v=w-d.
\tag{15}
\]

For the first representative,

\[
(KC)|_F=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\qquad L^4=I.
\tag{16}
\]

For the second,

\[
(KC)|_F=\begin{pmatrix}-1&0\\-3&-1\end{pmatrix}
=-\tau_d^{-3}|_F,
\qquad L|_F=-\tau_d^3|_F.
\tag{17}
\]

Both operators are identity on \(E\). Thus the norm-three root node \(L\) has a positive rank-one logarithm at eigenvalue \(-1\), and the opposite boundary \(KC=L^{-1}\) on the remaining MUM side has the negative sign. Equation (17) fixes the orientation used in the subsequent ghost calculation.

These are exact actual root forms, obtained from bounded lattice data and the Hodge assignment at the finite node. They are not obtained by transferring a limiting identity across the remaining infinite-order collar. The further degeneration of the complementary branch is a separate question.
