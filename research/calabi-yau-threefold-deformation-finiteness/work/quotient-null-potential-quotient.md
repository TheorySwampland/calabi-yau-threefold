# Every continuous potential fiber carries a Chern current

Date: 2026-10-14. Status: a topological consequence of the new actual defect-annihilation identity. Every fiber of the quotient defined by continuous bounded null-potential differences supports a nonzero positive closed curve current. All but at most countably many fibers are Zariski dense. This quotient is not asserted to be an analytic space or a nef reduction.

Further continuation: in the one-point case, [closed Lebesgue decomposition](quotient-null-green-lebesgue.md) and [singular-overlap rigidity](quotient-null-singular-overlap.md) now make every actual Green current and their common square absolutely continuous. This gives neither smoothness nor bounded-canonical identification. The latter has the precise [smooth-obstacle envelope criterion](quotient-null-envelope-gap.md).

Continuation: [max gluing](quotient-null-potential-fiber.md) proves that every fiber is connected and pseudoconcave, and finite-area fibers are analytic curves. The separate [energy–transport identity](quotient-null-potential-transport.md) makes the measurable potential law injective on bounded positive representatives of one fixed class. Neither result promotes the continuous quotient to an analytic space or identifies discontinuous canonical representatives in the one-point case.

## Setting

Work in the accepted rank-four residual geometry. Fix a Kähler form \(h\) with class \(H\), and normalize the smooth Calabi–Yau volume measure \(\mu\) by \(\mu(X)=1\). Let \(W\) be the three-dimensional null space, and let \(K_b^\circ\) be the relative interior of the cone of null classes admitting bounded positive potentials.

The [potential algebra](quotient-null-potential-algebra.md) supplies one class-independent real vector space \(\mathcal V\) of bounded functions. For any \(D\in K_b^\circ\), it consists of constants and scalar multiples of global potential differences between bounded positive currents of class \(D\). It is a vector lattice, and its uniform closure is an algebra. The actual automorphism group preserves \(\mathcal V\).

For the selected canonical current \(P_D\), put

\[
a_D=D^2H>0,\qquad
R_D=\frac{P_D^2}{a_D},\qquad
\sigma_D=h\wedge R_D.
\tag{1}
\]

Then \(R_D\) is positive and closed, its \(H\)-mass is one, and

\[
[R_D]=\gamma:=\frac{c_2(X)}{c_2(X)H}.
\tag{2}
\]

The new [defect-annihilation theorem](quotient-null-multiplier-contact.md) and class absorption give

\[
\int_Xv\,d\sigma_D=\int_Xv\,d\mu
\qquad(v\in\mathcal V).
\tag{3}
\]

The [compact truncation argument](quotient-null-interior-rigidity.md) also makes \(vR_D\) closed for every \(v\in\mathcal V\). More generally, bounded Borel functions of any prescribed countable family of these observables reweight \(R_D\) to closed currents. The proof below only needs the continuous, uniformly closed part of this statement.

## The compact quotient

Define

\[
\mathcal A_c=\overline{\mathcal V\cap C(X,\mathbf R)}^{\|\cdot\|_\infty}.
\tag{4}
\]

This is a unital closed real vector lattice. It is separable because \(C(X,\mathbf R)\) is separable. Choose a countable family \((f_j)_{j\ge1}\) whose real linear span is uniformly dense in \(\mathcal A_c\), normalize its members so that \(\|f_j\|_\infty\le1\), and set

\[
\pi:X\longrightarrow Q\subset[-1,1]^{\mathbf N},\qquad
\pi(x)=(f_j(x))_{j\ge1},\qquad Q=\pi(X).
\tag{5}
\]

The space \(Q\) is compact, metrizable, and connected. Its fibers have the intrinsic description

\[
\pi(x)=\pi(y)
\quad\Longleftrightarrow\quad
v(x)=v(y)\ \text{for every }v\in\mathcal V\cap C(X,\mathbf R).
\tag{6}
\]

Thus the equivalence relation and quotient topology do not depend on the dense family. Each element of \(\mathcal A_c\) descends continuously to \(Q\), because a continuous surjection from a compact space to a Hausdorff space is a quotient map. The descended vector lattice contains the constants and separates the points of \(Q\). The real lattice Stone–Weierstrass theorem therefore gives

\[
\mathcal A_c=\pi^*C(Q,\mathbf R).
\tag{7}
\]

No continuity of the canonical potential is needed in this definition. In particular, \(\mathcal V\cap C(X)\) is taken after forming global potential differences; it does not require every positive representative to have a continuous potential.

Uniform approximation in (3) proves

\[
\boxed{\pi_*\sigma_D=\pi_*\mu=:\nu.}
\tag{8}
\]

The probability measure \(\nu\) has full support on \(Q\). Indeed, if \(O\subset Q\) is nonempty and open, then \(\pi^{-1}(O)\) is a nonempty open subset of \(X\), and the smooth positive measure \(\mu\) gives it positive mass.

Likewise, if \(f\in C(Q,\mathbf R)\), then \(f(\pi)R_D\) is closed. Approximate \(f(\pi)\) uniformly by elements of \(\mathcal V\cap C(X)\); the associated weighted currents converge in mass, and closedness passes to the limit.

## A current on every fiber

**Theorem.** For every \(q\in Q\), there is a positive closed curve current \(S_q\) such that

\[
\boxed{
[S_q]=\gamma,\qquad
\int_Xh\wedge S_q=1,\qquad
\operatorname{supp}S_q\subseteq\pi^{-1}(q).
}
\tag{9}
\]

**Proof.** Fix a compatible metric on \(Q\). For each positive integer \(j\), choose a continuous function \(\chi_j:Q\to[0,1]\) which equals one near \(q\) and has support in the closed ball of radius \(1/j\) about \(q\). Full support in (8) gives

\[
m_j=\int_Q\chi_j\,d\nu>0.
\]

The current

\[
S_j=\frac{\chi_j(\pi)}{m_j}R_D
\tag{10}
\]

is positive and closed, has \(H\)-mass one, and is supported in \(\pi^{-1}(\operatorname{supp}\chi_j)\). Its class is \(\gamma\): the closed-weight argument in [the interior-rigidity note](quotient-null-interior-rigidity.md) shows that every positive weighted subcurrent of a Chern-ray current has class on the same ray, and the mass fixes its scalar.

Compactness of positive closed currents of fixed mass gives a weakly convergent subsequence \(S_j\rightharpoonup S_q\). Positivity, closedness, the mass, and the cohomology class pass to the limit. If \(x\notin\pi^{-1}(q)\), continuity of \(\pi\) gives a neighborhood of \(x\) disjoint from the supports in (10) for all sufficiently large \(j\). Hence \(x\notin\operatorname{supp}S_q\). This proves (9). \(\square\)

In particular, no fiber of \(\pi\) is finite. A positive closed curve current supported on finitely many points vanishes by the support theorem, contradicting its mass in (9). Thus the continuous admissible potential differences have no singleton equivalence class anywhere on \(X\).

The theorem does not choose \(S_q\) uniquely or continuously. Its support need not equal the whole fiber, and it need not contain a specified point of that fiber. These distinctions matter when attempting to obtain an ambient foliation.

## Only countably many fibers can fail Zariski density

Choose an integral class \(D_0\in K_b^\circ\) with

\[
D_0^2V>0
\qquad\text{for every prime divisor }V\subset X.
\tag{11}
\]

The [analytic-support theorem](quotient-null-extremal.md#analytic-support-rigidity) proves that every positive closed \(D_0\)-null curve current supported on a proper analytic subset is a finite nonnegative sum of \(D_0\)-null curves. It also proves that there are only countably many such integral curves. Enumerate them as \(C_1,C_2,\ldots\), allowing the list to be empty or finite.

Every \(v\in\mathcal V\) is constant on each \(C_k\). To see this, use class absorption to express \(v\), up to scale and a constant, as the difference of two bounded positive potentials in \(D_0\). Pull the two positive currents back to the normalization of \(C_k\). Their degrees are zero, so both pullbacks vanish. Their bounded global potential difference is harmonic on that compact connected curve, and is therefore constant. Passing to uniform limits gives

\[
\pi(C_k)=\{q_k\}
\tag{12}
\]

for some \(q_k\in Q\).

**Corollary.** If \(q\notin\{q_k:k\ge1\}\), then \(\pi^{-1}(q)\) is Zariski dense in \(X\). Consequently, at most countably many quotient fibers can fail to be Zariski dense.

**Proof.** If \(\pi^{-1}(q)\) were contained in a proper analytic subset, so would \(S_q\). Its class (2) is \(D_0\)-null. By the analytic-support theorem,

\[
S_q=\sum_{k\in I}b_k[C_k],\qquad b_k>0,
\]

for a nonempty finite set \(I\). Any \(k\in I\) then satisfies \(C_k\subset\pi^{-1}(q)\), so (12) gives \(q=q_k\), a contradiction. \(\square\)

Every exceptional fiber that is not Zariski dense has \(\mu\)-mass zero, since it lies in a proper analytic subset. The exceptional set of quotient values is countable, so these fibers together have zero \(\mu\)-mass. This conclusion agrees with the conditional-current nonconcentration theorem, but the current existence in (9) applies even at exceptional quotient values.

If \(Q\) is not a point, it is an uncountable compact connected metric space. It then has uncountably many pairwise disjoint closed fibers which are Zariski dense. If every fiber instead contains a \(D_0\)-null algebraic curve, (12) would make \(Q\) countable, hence a point. Neither alternative is excluded by the current argument.

## The one-point alternative

Suppose instead that \(Q\) is a point. Then every continuous member of \(\mathcal V\) is constant. This gives a precise rigidity statement for continuous positive representatives, even though it does not identify every bounded representative.

Choose three independent actual Green classes \(\alpha_i\) and their Hölder positive currents \(T_i\). Define the linear map

\[
L:W\longrightarrow\{\text{real closed currents with Hölder potentials}\},
\qquad L\left(\sum_i e_i\alpha_i\right)=\sum_i e_iT_i.
\tag{13}
\]

**Proposition.** If \(Q\) is a point, every positive current \(P\) of a class \(E\in W\) with continuous potentials equals \(L(E)\). In addition there is a positive closed, invariant, moderate laminar current \(R_*\), of class \(c_2(X)\), such that

\[
L(v)\wedge L(w)=B(v,w)R_*\qquad(v,w\in W),
\tag{14}
\]

where \(vw=B(v,w)c_2(X)\). Consequently all continuous positive representatives of interior null classes have the same normalized square.

**Proof.** Write \(E=\sum_i e_i\alpha_i\), fix positive numbers \(b_i\), and set \(D_*=\sum_i b_i\alpha_i\). Choose \(\delta>0\) so small that \(b_i-\delta e_i>0\) for every \(i\). The two currents

\[
\delta P+\sum_i(b_i-\delta e_i)T_i,
\qquad
\sum_i b_iT_i
\tag{15}
\]

are positive, have continuous potentials, and represent the same interior class \(D_*\). Their global potential difference is a continuous member of \(\mathcal V\), by its class-independent definition. It is therefore constant, so (15) are equal. Subtracting their common terms proves \(P=L(E)\). This also proves \(L(\alpha)=T_\alpha\) for every actual Green class, not only the chosen basis.

Products of values of \(L\) are defined by bilinearity from the bounded positive \(T_i\). For each smooth test form, the quadratic form obtained from \(L(v)^2\) vanishes at every Green eigenray, since \(T_\alpha^2=0\). The actual non-elementary group supplies infinitely many distinct rays on the irreducible projective null conic. The conic argument in [the order-rigidity note](quotient-null-canonical-order.md#the-forced-common-square) therefore gives \(L(v)^2=q(v)R_*\), with

\[
R_*=\frac{L(D_*)^2}{q(D_*)}\ge0.
\]

Polarization proves (14). For any hyperbolic automorphism with Green currents \(T_+,T_-\),

\[
R_*=\frac{T_+\wedge T_-}{B(\alpha_+,\alpha_-)}.
\tag{16}
\]

This identifies \(R_*\) with an actual moderate laminar Green product. Pullback preserves positivity and continuity of potentials. Applying the uniqueness already proved to \(g^*T_i\) gives \(g^*L(v)=L(g^*v)\) on the basis and hence on \(W\). Since the actual group preserves \(q\), (14) implies invariance of \(R_*\). \(\square\)

The proposition asserts uniqueness wherever a continuous positive representative exists. It does not prove positivity of \(L(E)\) for every bounded-positive class \(E\), or continuity of the selected canonical potentials. If a canonical potential is continuous, its current does equal \(L(E)\); otherwise that identification remains open. Thus the one-point alternative yields an invariant laminar Chern current but still does not supply the missing coherent foliation.

## Scope

The actual automorphism group acts continuously on \(Q\): it preserves \(\mathcal V\), hence \(\mathcal A_c\) and the equivalence relation (6). The map \(\pi\) is equivariant, and \(\nu\) is invariant because \(\mu\) is invariant.

The new input beyond the earlier almost-everywhere conditional-current decomposition is the full-support law (8), supplied by the actual Ricci-flat defect-annihilation identity. It upgrades existence of a supported conditional current to existence on every continuous potential fiber. It does not supply a complex structure on \(Q\), connectedness of individual fibers, a holomorphic tangent distribution, or a section of an interior null line bundle. In particular, the quotient in (5) cannot yet replace the missing coherent numerical foliation.
