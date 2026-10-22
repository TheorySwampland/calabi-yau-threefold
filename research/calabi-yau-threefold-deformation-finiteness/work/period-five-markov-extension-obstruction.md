# The split five-conifold node has a nonadmissible elliptic extension

Date: 2026-10-16. Batch 37. The terminal C3 child in the split single-C5 profile has an exact rank-three extension whose local class is nonzero only at its regular MUM attachment. After giving its elliptic quotient weight minus one, this extension cannot underlie an admissible normal function on the completed four-puncture child.

This extension argument alone does not exclude the actual finite-collar degeneration. No construction currently turns its rescaled extension into an admissible normal function while retaining that nonzero class. The result identifies the specific extra assertion that such an approach would need, and why the pure component limit alone does not supply it. A separate [direct collar estimate](period-anchored-regular-collar.md#application-to-the-terminal-three-conifold-attachment) excludes this split profile without constructing that mixed limit.

## The exact extension on the terminal child

Use the split case of the [single-five theorem](period-single-five-conifold-branch.md#the-c3-child-is-terminal-and-has-middle-degree-one). The child is an unsplit four-puncture sphere with three original positive conifolds and one external node. Let

\[
P=\tau_u\tau_v\tau_w
\]

be the product seen from the positive root. It is positive regular MUM. The child sees \(P^{-1}\), and its pure limit has zero outer arrow and middle degree one.

The three vanishing vectors are independent. Their span and radical are

\[
W=\langle u,v,w\rangle=\ell^\perp,
\qquad
\ell=\operatorname{rad}(W)=\ker(P-I).
\tag{1}
\]

Every conifold fixes \(\ell\) pointwise. The nondegenerate symplectic quotient

\[
M=W/\ell
\tag{2}
\]

is the irreducible rank-two quotient of the child representation. It has nontrivial unipotent monodromy at each of its four punctures. The nonzero Markov pairings ensure that no projected original vector vanishes, and the node quotient is nontrivial because \(P\) is regular.

Dualizing the invariant sequence gives an exact sequence of rational local systems on the four-puncture sphere \(S\):

\[
0\longrightarrow M^*\longrightarrow W^*
\longrightarrow \ell^*\longrightarrow0,
\qquad \ell^*\simeq\mathbf Q.
\tag{3}
\]

Choose a nonzero rational generator of \(\ell\) to make the final identification. This changes the extension class by a nonzero scalar and does not change whether its local restrictions vanish.

## The three original local classes vanish

Consider an original conifold \(T=I+aa^tJ\), with \(a\in W\). Its projection \(\bar a\in M\) is nonzero. Choose \(b\in W\) with \(\omega(a,b)\ne0\). Then

\[
E=\langle a,b\rangle
\]

is a nondegenerate two-plane complementary to \(\ell\), and it is invariant under \(T\): the displacement of every vector is a multiple of \(a\). Consequently

\[
W=\ell\oplus E
\]

splits the local representation. Dualizing shows that the restriction of (3) to a punctured disk about this original marking is split.

Thus the three original punctures contribute zero to the local extension class. This uses the exact original rank-one matrices, not a transfer of the limiting child flags.

## The node class is nonzero

Let \(N=\log(P^{-1})\). On the full four-dimensional space it has a single Jordan block of size four. On

\[
W=\ker N^3
\]

it has a single block of size three, whereas the quotient \(M\) has one block of size two.

For a local extension

\[
0\to H\to E\to\mathbf Q\to0
\]

with unipotent monodromy, choose a lift \(e\in E\) of \(1\). Its rational local class is represented by

\[
[Ne]\in H/NH.
\tag{4}
\]

Changing the lift adds an element of \(NH\). Using \(T-I\) instead of \(N\) gives the same vanishing criterion, since \((T-I)/N\) is an invertible polynomial in \(N\).

Apply this to (3) at the node. If (4) vanished, a different lift would lie in \(\ker N\), splitting off a trivial rank-one summand. The local Jordan type on \(W^*\) would then be \([2,1]\). Its actual type is \([3]\), so

\[
\boxed{[Ne]\ne0\quad\text{at the MUM node}.}
\tag{5}
\]

The target space in (4) is one-dimensional. Finite base change replaces \(N\) by a nonzero integer multiple and cannot make the class zero.

## This one local class determines the global extension

For the irreducible rank-two system \(M^*\), the four local displacements have rank one. The parabolic index formula gives

\[
\dim H^1_{\mathrm{par}}(S,M^*)=4-2\cdot2=0.
\tag{6}
\]

Also \(H^0(S,M^*)=0\), and the Euler characteristic of a rank-two local system on a four-puncture sphere is \(-4\). Thus

\[
\dim H^1(S,M^*)=4.
\]

Each puncture has one-dimensional local cohomology \(M^*/(T_i-I)M^*\). The restriction map has parabolic cohomology as its kernel, so it is an isomorphism:

\[
H^1(S,M^*)\xrightarrow{\sim}
\bigoplus_{i=1}^4 M^*/(T_i-I)M^*.
\tag{7}
\]

Therefore (3) has a precise cohomological description: three coordinates in (7) are zero and the node coordinate is nonzero. In particular, it is not a globally split extension and cannot be replaced by a parabolic extension without losing the regular MUM block.

## Why an admissible normal function cannot retain it

The limiting middle system has Hodge types \((2,1)\) and \((1,2)\). Its dual, with a Tate twist by \(-1\), is a polarized variation

\[
H=M^*(-1)
\]

of weight minus one and types \((-1,0),(0,-1)\). Its underlying rational local system is the same as that of \(M^*\). Consider the additional proposal of giving (3) the mixed-Hodge weights

\[
\operatorname{Gr}_{-1}^{\mathcal W}=H,
\qquad
\operatorname{Gr}_{0}^{\mathcal W}=\mathbf Q(0).
\tag{8}
\]

For an admissible normal function on a curve, the local extension class at a boundary point is torsion integrally, hence zero rationally. This is the smooth-divisor statement in [Brosnan–Pearlstein, Remark 1.10](https://www.math.umd.edu/~pbrosnan/Papers/zero-locus-smooth.pdf). Their Corollary 2.1.9 and discussion of type-I nilpotent orbits give the equivalent rational statement: admissibility supplies an \(N\)-invariant splitting of this two-step weight filtration.

Such a splitting would contradict (5). Therefore

\[
\boxed{\text{The exact extension (3), with weights (8), is not admissible at its node}.}
\tag{9}
\]

This uses only a necessary condition for admissibility. It does not require constructing a Hodge filtration on (3), and it holds after every finite cover of the node.

## The missing implication for an actual collar

The actual prelimit object is a pure weight-three variation on a domain with a finite annular boundary. The invariant real line \(\ell\) is not a pure weight-three Hodge substructure: a nonzero real Hodge structure of odd weight cannot have real dimension one. Hence (8) is an additional proposed limiting structure, not the inherited Hodge filtration of the prelimit variation.

On the pure child limit the outer plane becomes constant and the rank-three extension can contract to its semisimplification. That process can erase the nonzero class in (5). Component convergence and conservation of Hodge energy alone do not produce an admissible mixed variation retaining it.

An exclusion via normal functions would therefore require a separate theorem: a rescaling of the actual polarized collar and terminal child must yield an admissible mixed variation with the elliptic graded quotient (8), while preserving a nonzero normalized node class. If that theorem were proved, (9) would supply an alternative exclusion of the split single-C5 profile. The direct collar argument instead proves that a retained regular logarithm at the positive root has norm tending to zero at the terminal end, contradicting its retained middle monodromy. The unsplit five-conifold profile remains open.

The computation here gives a concrete cohomological obstruction and distinguishes it from the missing analytic compactification statement. No old certificate is rerun and no numerical test is needed.
