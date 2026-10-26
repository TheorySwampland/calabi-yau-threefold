# Quartic multiplication on an elliptic fixed chain

Date: 2026-10-27. Status: direct multiplication theorem, pending separate mathematical review. The intrinsic quartic defect of an actual fixed chain stabilizes on a finite cycle. It is exactly one whenever the degree-zero normal character is nontrivial, including torsion characters. The subsequent [exact fixed-quotient theorem](canonical-quartic-fixed-quotient.md) identifies the actual quartic space with the quotient on the full fixed divisor, so the intrinsic direct-sum count below is also the full-ring count whenever the full support has the stated disjoint decomposition.

## Result

Use the actual smooth canonical resolution and the surviving block of [the fixed-cycle classification](atomic-fixed-cycle-multiplicity.md):

$$
E-R_1-\cdots-R_n,
\qquad KE=1,\quad E^2=-1,\quad p_a(E)=1,
\qquad KR_i=0,\quad R_i^2=-2.
\tag{1}
$$

The doubled canonical system is free. For a cycle $D$ supported on this block, put

$$
\mathcal Q(D)=\frac{H^0(D,4K)}{\operatorname{im}\bigl(\operatorname{Sym}^2H^0(D,2K)\to H^0(D,4K)\bigr)}.
\tag{2}
$$

Let

$$
D=mE+\sum_{i=1}^n a_iR_i,\qquad m>0,
\qquad DR_i\le0\quad(1\le i\le n).
\tag{3}
$$

The last condition is automatic when $D$ is the portion of the actual full fixed divisor supported on this selected block. Define

$$
P_s=sE+\sum_{i=1}^n\min(s,n+1-i)R_i,
\qquad s=\min(m,n+1).
\tag{4}
$$

Then restriction through a common enlargement gives a canonical isomorphism

$$
\boxed{\mathcal Q(D)\simeq\mathcal Q(P_s),
\qquad
1\le\dim\mathcal Q(D)\le h^1(D,\mathcal O_D)\le\min(m,n+1).}
\tag{5}
$$

For $n\ge1$, let $p=E\cap R_1$ and retain the actual normal character from [the cohomology theorem](elliptic-chain-cohomology-cycle.md):

$$
T=\mathcal O_E(-E-R_1)=K|_E\otimes\mathcal O_E(-p).
\tag{6}
$$

One has the stronger conclusion

$$
\boxed{T\not\cong\mathcal O_E\quad\Longrightarrow\quad\dim\mathcal Q(D)=1.}
\tag{7}
$$

No restriction on the order of $T$ is needed. If $m=1$ or $n=0$, the same equality holds without a condition on $T$. The integral genus-one curve $E$ may be nodal or cuspidal; smoothness is needed only at the displayed attachment point, where it is already known.

For arbitrary effective $D$ supported on the block, without (3), the upper bound

$$
\dim\mathcal Q(D)\le h^1(D,\mathcal O_D)
\tag{8}
$$

still holds. The stabilization in (5) is the step that uses (3).

## A free pencil bounds the intrinsic cokernel

Every effective subcycle $A$ of the block has $p_a(A)\le1$, and a nonzero pure null subcycle has $p_a(A)\le0$. Consequently the all-subcurve duality criterion gives

$$
H^1(D,2K)=0
\tag{9}
$$

for every effective cycle $D$ supported there. This is the same numerical input used in the cohomology theorem.

Choose a pencil of doubled canonical sections generating $\mathcal O_D(2K)$. Such a pencil exists because $|2K|$ is free and $D$ is one-dimensional: choose one section not vanishing on any component, then a second avoiding its finitely many zeros on the reduced support. Generation on every nonreduced stalk follows from Nakayama's lemma. The exact pencil sequence is

$$
0\longrightarrow\mathcal O_D
\longrightarrow\mathcal O_D(2K)^{\oplus2}
\longrightarrow\mathcal O_D(4K)
\longrightarrow0.
\tag{10}
$$

By (9), the cokernel of multiplication by this pencil is $H^1(D,\mathcal O_D)$. Allowing all doubled canonical sections can only decrease the cokernel. This proves (8).

## Adding null thickness preserves multiplication

Suppose $D$ satisfies $DR_i\le0$, and let $N$ be any effective null cycle on the same chain. Since $-D$ has nonnegative degree on every component of $N$, the all-subcurve criterion gives

$$
H^1(N,qK-D)=0\qquad(q=2,4).
\tag{11}
$$

The cycle exact sequence therefore makes restriction onto $D$ surjective in both degrees:

$$
0\longrightarrow H^0(N,qK-D)
\longrightarrow H^0(D+N,qK)
\longrightarrow H^0(D,qK)
\longrightarrow0.
\tag{12}
$$

A general global doubled canonical section $u$ is a unit on $N$. Indeed, it can be chosen nonzero on every null component; its restriction to each rational component has degree zero, so it has no zero there. The same assertion then holds on every thickening. Multiplication by $u$ identifies

$$
H^0(N,2K-D)\xrightarrow{\ \sim\ }H^0(N,4K-D).
\tag{13}
$$

The first space embeds into $H^0(D+N,2K)$ as sections vanishing on $D$. Hence the entire kernel of degree-four restriction in (12) consists of products. Since the degree-two restriction is surjective, restriction induces

$$
\boxed{\mathcal Q(D+N)\xrightarrow{\ \sim\ }\mathcal Q(D).}
\tag{14}
$$

This is an assertion about the actual multiplication maps on thick schemes, rather than only their dimensions.

For an actual fixed block, write $Z=D+Z_{\mathrm{out}}$ on the resolution. Since $M=K-Z$ is nef and $KR_i=0$,

$$
DR_i=ZR_i-Z_{\mathrm{out}}R_i
=-MR_i-Z_{\mathrm{out}}R_i\le0.
\tag{15}
$$

Thus (14) applies even when an outside positive fixed component meets a null vertex of the selected block.

## Stabilization above the canonical cycle

Set

$$
C=P_{n+1}=(n+1)E+nR_1+\cdots+R_n.
\tag{16}
$$

The cohomology theorem proves that $-C$ has the same intersection degrees as $K$ on all block cycles, and that

$$
H^1(A,-C)=H^1(A,2K-C)=H^1(A,4K-C)=0
\tag{17}
$$

for every effective cycle $A$ supported on the block. In particular restriction from $C+A$ onto $C$ is surjective in degrees two and four.

Choose a doubled canonical pencil generating on $A$. Twisting its pencil sequence by $2K-C$ gives

$$
0\longrightarrow\mathcal O_A(-C)
\longrightarrow\mathcal O_A(2K-C)^{\oplus2}
\longrightarrow\mathcal O_A(4K-C)
\longrightarrow0.
\tag{18}
$$

By (17), all degree-four sections vanishing on $C$ are products of doubled canonical sections on $C+A$. Thus

$$
\boxed{\mathcal Q(C+A)\xrightarrow{\ \sim\ }\mathcal Q(C).}
\tag{19}
$$

For $m\le n+1$, both $D$ and $P_m$ are nonpositive on every null component. Their coefficientwise maximum differs from each by a pure null cycle, so (14) identifies their cokernels. For $m\ge n+1$, enlarge $D$ coefficientwise to $D\vee C$. The enlargement from $D$ is pure null and preserves its cokernel by (14); the enlargement from $C$ preserves the cokernel by (19). This proves the isomorphism in (5), including the isolated case $n=0$.

## The finite filtration

Write $B_j=E+R_1+\cdots+R_j$, with $B_0=E$, and put $P_0=0$. For $0\le k<s$, one has

$$
P_{k+1}-P_k=B_{n-k}.
\tag{20}
$$

Filter $H^0(P_s,qK)$ by sections vanishing on $P_k$. The successive quotient is

$$
H^0(B_{n-k},qK-P_k)
\simeq H^0(E,A_q\otimes T^k),
\qquad A_q=qK|_E,
\qquad q=2,4.
\tag{21}
$$

To justify exactness on sections, each successive layer has degree $q>0$ on $E$ and degree zero on its rational tail, hence has vanishing $H^1$. Restriction to $E$ identifies its global sections with the right side of (21). The identification follows from $\mathcal O_E(-P_k)=T^k$ for $k\le n$, together with the degree-zero rational tail.

The filtration is multiplicative. Indeed,

$$
P_i+P_j\ge P_{i+j}\qquad(i+j\le s),
\tag{22}
$$

componentwise. When $i+j=k<s$, the difference in (22) is supported on null components disjoint from $B_{n-k}$, including its attachment to the next component. Therefore the induced graded multiplication is the usual product

$$
H^0(E,A\otimes T^i)\otimes H^0(E,A\otimes T^j)
\longrightarrow H^0(E,A^2\otimes T^k),
\qquad A=2K|_E,\quad\deg A=2.
\tag{23}
$$

The degree-zero quotient is multiplication on $E$ itself. A degree-two line bundle on an integral Gorenstein genus-one curve is free and has two sections. Its symmetric square has dimension three and injects into the four-dimensional space of degree-four sections: the associated degree-two map to $\mathbf P^1$ is surjective, so its three pulled-back quadratic monomials are independent. Thus the cokernel at this first layer has dimension one. Restriction onto this layer is surjective in both degrees, proving the lower bound in (5).

## A nontrivial character fills every later layer

For two degree-two line bundles $A_1,A_2$ on an integral Gorenstein genus-one curve, the pencil sequence for $A_1$, twisted by $A_2$, shows

$$
A_1\not\cong A_2
\quad\Longrightarrow\quad
H^0(A_1)\otimes H^0(A_2)\twoheadrightarrow H^0(A_1A_2).
\tag{24}
$$

Here the only possible cokernel is $H^1(A_2A_1^{-1})$, which vanishes for a nontrivial degree-zero line bundle. A degree-two line bundle is free even when $E$ is singular: its Euler characteristic is two, and its first cohomology remains zero after imposing any one point, by duality and the degree of the corresponding rank-one torsion-free sheaf.

Fix $1\le k<s$. If $T^k$ is nontrivial, the product with indices $(0,k)$ in (23) is surjective by (24). Suppose instead that $T^k$ is trivial. If $T^2$ is nontrivial, the product with indices $(1,k-1)$ is surjective, since $A\otimes T$ and $A\otimes T^{-1}$ are distinct. These indices are available: a nontrivial character with $T^2\ne\mathcal O_E$ cannot first become trivial before $k=3$.

It remains to consider nontrivial two-torsion. Then $k$ is even and at least two. The products with indices $(0,k)$ and $(1,k-1)$ give the two three-dimensional subspaces

$$
\operatorname{im}\operatorname{Sym}^2H^0(E,A),
\qquad
\operatorname{im}\operatorname{Sym}^2H^0(E,A\otimes T)
\subset H^0(E,A^2).
\tag{25}
$$

They are distinct. If they coincided, their common free three-dimensional system would define the same map to a nonsingular conic. Factoring through that conic and its unique degree-one line bundle would identify the two degree-two pencils, forcing $A\cong A\otimes T$. This contradicts $T\ne\mathcal O_E$. The two distinct hyperplanes therefore span all of $H^0(E,A^2)$.

Every positive layer of the target filtration is consequently filled by products. Lift successively along the finite filtration; only the one-dimensional first-layer cokernel remains. This proves (7). For $m=1$, $s=1$, so the first layer is the entire controlling cycle and the same conclusion is immediate. The pencil bound (8) and the cohomology theorem finish (5).

## The global restriction boundary

Let $Z$ be the full canonical fixed divisor on the regular minimal surface. Nef-big vanishing, with $M=K-Z$ nef and big, gives

$$
H^0(S,qK)\twoheadrightarrow H^0(Z,qK)
\qquad(q=2,4),
\tag{26}
$$

because $qK-Z=K+((q-2)K+M)$. Every canonical section vanishes on $Z$. Hence restriction induces a surjection

$$
\boxed{Q_4\bigl(R(S,K)\bigr)\twoheadrightarrow\mathcal Q(Z).}
\tag{27}
$$

If the full fixed support is a disjoint union of the selected elliptic blocks and pure null configurations, (2) decomposes as a direct sum over these supports. Pure null cycles have zero intrinsic cokernel by (8). In particular each elliptic block contributes at least one independent quotient of the actual primitive quartic space. A coefficient-one block, or a block with nontrivial normal character, contributes exactly one to this intrinsic quotient.

For the actual minimum-selector source, the [exact fixed-quotient theorem](canonical-quartic-fixed-quotient.md#result) proves that (27) is an isomorphism. Consequently a full disjoint union of selected blocks contributes exactly one primitive quartic per block whenever each block has coefficient one, is isolated, or has nontrivial normal character; arbitrary positive and null multiplicities are allowed under (3). If a selected block meets an outside positive fixed component, the full intrinsic quotient still retains that internal attachment and cannot be replaced by a direct sum without a further argument. The global kernel between the full fixed divisor and the actual ring is now zero.
