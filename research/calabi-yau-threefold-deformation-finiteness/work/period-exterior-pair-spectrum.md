# Integral Jordan retention excludes the exterior pair carrier

Date: 2026-10-14. Status: a proved obstruction to an actual five-punctured exterior component carrying positive outer Higgs energy after either specified order-six pair is detached. It eliminates the remaining necessary profile \((a,b)=(1/6,5/6)\) in the [exterior cut calculation](period-exterior-cut-divisor.md#finite-pair-carrier-filter). A short exact trace also excludes every polarized component limit in either fixed marking below, even with zero outer energy. The positive-energy obstruction survives arbitrary internal changes of marking; it uses integral traces, rather than the determinant divisor or a classification of simple curves.

## Actual pair tuple

Continuation, 2026-10-16: [the exterior mixed-node theorem](period-exterior-k-zero-outer.md) closes the remaining middle-arrow-zero case at the component containing \(K\), in arbitrary further stable degenerations of the six-punctured exterior. It combines the retained integral trace argument with a five-pattern rank budget and parabolic-order constraints. It does not exclude positive outer energy on every other exterior component.

Use the vectors and matrices of the [exterior tuple](period-exterior-cut-divisor.md#exterior-tuple), in particular

\[
R=\tau_r,\qquad K=(\tau_{e_2+3f_1}\tau_{f_2})R^{-1},
\qquad K^6=I-6rr^tJ\ne I.
\tag{1}
\]

The two root tuples obtained by the indicated Hurwitz moves and collapsing the adjacent pair are

\[
\begin{aligned}
\mathcal R_{a,n}
 &=\bigl(T',\tau_aR,R^{-1}\tau_cR,R^{-1}\tau_eR,K\bigr),\\
\mathcal R_{c,n}
 &=\bigl(T',\tau_a,\tau_cR,R^{-1}\tau_eR,K\bigr).
\end{aligned}
\tag{2}
\]

Both have product one. Their pair product has order six and displacement rank two. The other boundary types are one original MUM point, two positive conifolds, and the original mixed exterior node \(K\). All matrices are integral. This concerns the actual Hurwitz roots: the conjugation of the remaining conifolds in (2) is retained.

Consider any sequence of these restrictions, with arbitrary integer parameters, that converges after independent real symplectic normalization to the monodromy of a pure polarized CY-type VHS on a five-punctured sphere. The component convergence of [period-component-energy.md](period-component-energy.md#independently-normalized-component-limit) supplies precisely such convergence when this sphere is a component of an actual stable limit. The conclusion below is

\[
\boxed{\alpha=0\quad\text{on this limiting five-punctured component}.}
\tag{3}
\]

The parameter need not tend to infinity.

## Integral trace lemma

Let \(\rho_j:\Gamma\to\operatorname{GL}_d(\mathbf C)\) be representations with integral word traces. Suppose conjugates of their fixed finite generating tuples converge to an absolutely irreducible representation \(\rho_\infty\). Let \(F\) be any fixed noncommutative polynomial with integer coefficients in finitely many word matrices. Then

\[
F(\rho_\infty)=0
\quad\Longrightarrow\quad
F(\rho_j)=0\text{ for all sufficiently large }j.
\]

In particular, an absolutely irreducible limit cannot newly satisfy a fixed word relation, or the identity \(\rho(k)^m=I\).

Here is a finite proof, without choosing generators for a character ring. Burnside's theorem gives words \(w_1,\ldots,w_{d^2}\) whose limiting matrices form a basis of \(M_d(\mathbf C)\). Their nearby matrices still form a basis for sufficiently large \(j\). For each of these finitely many words,

\[
\operatorname{tr}\bigl(F(\rho_j)\rho_j(w_i)\bigr)
\in\mathbf Z.
\tag{4}
\]

The integrality follows by expanding \(F\): each summand is an integer multiple of a word trace. Convergence makes (4) tend to zero, so all these integers are eventually zero. Nondegeneracy of the trace pairing on \(M_d(\mathbf C)\) forces \(F(\rho_j)=0\). This proves the lemma. It is the polynomial-identity form of the character stabilization used in the [constant-root reduction](period-constant-root-pair.md#root-reduction).

Integral traces suffice. Neither bounded integral bases nor bounded symplectic normalizations are required. Rational coefficients are also allowed after clearing their fixed denominators.

## Negative node block

Write \(K_j\) for the normalized matrix at the original exterior node. Before normalization, (1) has a nonzero negative rank-one unipotent part. The sign is preserved by real symplectic conjugation and by any nonzero rank-one limit. The [rank-one nilpotent criterion](period-node-sign.md#nilpotent-criterion) therefore forces its disappearance in a pure polarized component limit:

\[
K_\infty^6=I.
\tag{5}
\]

Its characteristic polynomial is unchanged, so the remaining matrix has displacement rank two and is the finite positive order-six class. If the entire limiting component representation were absolutely irreducible, the integral trace lemma with \(k\) the \(K\)-peripheral and \(m=6\) would force \(K_j^6=I\) eventually. This contradicts (1). Consequently every such component limit is absolutely reducible.

This step makes no choice between the outer and middle Hodge assignments for the finite plane. It applies to any bounded integral component limit that contains the exact original \(K\)-peripheral and has both Higgs arrows nonzero.

## Fixed short trace

For the two specific tuples (2), there is an even shorter obstruction. Set \(N_r=rr^tJ\). For \(v=a,c\), one has \(\omega(r,v)=-1\), \(N_r^2=0\), and

\[
\begin{aligned}
\operatorname{tr}\bigl((K^6-I)\tau_vR\bigr)
 &=-6\operatorname{tr}(N_r\tau_vR)\\
 &=-6\operatorname{tr}(N_rN_v)
 =6\omega(r,v)^2=6.
\end{aligned}
\tag{6}
\]

Here the two extra terms vanish by \(N_r^2=0\), cyclicity of trace, and \(\operatorname{tr}N_r=0\). Thus each tuple in (2) satisfies the exact word identity

\[
\operatorname{tr}(K^6P_{\rm pair})-\operatorname{tr}(P_{\rm pair})=6.
\tag{7}
\]

If its fixed generator tuple had a bounded normalized polarized component limit, (5) would make the left-hand side tend to zero. This contradicts (7). Therefore neither fixed marking in (2) has any such component limit, without an irreducibility or positive-energy assumption. This calculation is independent of the parameter and does not require integrality.

An internal change of marking can conjugate the two peripheral representatives differently, so (7) is asserted only for the displayed markings and their simultaneous conjugates. The integral trace lemma, by contrast, still applies after arbitrary internal changes of marking whenever the limit is absolutely irreducible.

## Positive outer energy is impossible

Suppose contrary to (3) that \(\alpha\ne0\). The [fixed-vector lemma](period-component-energy.md#fixed-vector-lemma) gives no invariant vectors. For a rank-four self-dual local system on a punctured sphere, the [parabolic index formula](period-tree-parabolic-index.md#exact-gluing) then gives

\[
\sum_p\operatorname{rank}(T_p-I)\ge8.
\tag{8}
\]

After (5), the five peripheral displacement ranks are bounded by

\[
3,\ 2,\ 1,\ 1,\ 2,
\tag{9}
\]

in either order appropriate to (2). If both original conifolds became trivial, their rank sum would be at most seven, contradicting (8). At least one conifold therefore survives with rank one.

The middle arrow \(\beta\) must consequently be nonzero. Indeed, if \(\beta=0\), the flat bundle splits into the two conjugate dual rank-two chains

\[
(E^{3,0}\oplus E^{2,1})\ \oplus\ (E^{1,2}\oplus E^{0,3}).
\]

A unipotent element in this splitting has equal displacement ranks on the two blocks, and hence even total rank. It cannot be the surviving rank-one conifold. Equivalently, this is the rank-one clause in the [reducibility dichotomy](period-reducible-energy-stratum.md#subgroup-consequence).

Now \(\alpha\ne0\) and \(\beta\ne0\) make the complex local system absolutely irreducible by that [dichotomy](period-reducible-energy-stratum.md#reducibility-dichotomy). This contradicts the preceding section, proving (3). In particular the outer assignment at \(K\) with \((a,b)=(1/6,5/6)\) cannot arise from the actual integral tuples, despite satisfying the local divisor inequalities.

## Scope

The argument allows parameter-dependent changes of marking on the retained five-punctured component, provided it still has the same five peripheral types and the original \(K\)-boundary. Conjugating that boundary changes neither integral word traces nor the nonvanishing of \(K^6-I\). Thus a fixed list of short simple curves is unnecessary for this obstruction.

Further degeneration can distribute energy among additional components. The trace lemma still rules out a component with both arrows nonzero if it retains the original \(K\)-boundary. More generally, on any component at \(K\), positive outer energy together with a retained rank-one unipotent boundary forces \(\beta\ne0\) and gives the same contradiction. This includes any original conifold that remains nontrivial in that component limit.

The lemma does not rule out a component elsewhere in the exterior tree, or a component at \(K\) whose positive outer energy lies on the \(\beta=0\) axis and whose other boundaries no longer satisfy (9). A component containing no original conifold, or one on which all original conifolds disappear, needs a separate reason forcing \(\beta\ne0\).

The finite spectrum of \(K\) alone supplies no such reason. In a complex Lagrangian block of the conjugate dual splitting, a unitary element can act as \(\operatorname{diag}(\zeta_6,1)\), with \(\operatorname{diag}(\zeta_6^{-1},1)\) on its conjugate dual. This gives exactly the required four eigenvalues and the outer finite-plane assignment. A general \(\mathrm U(1,1)\) block can have this nontrivial determinant character; it is not restricted to the repeated eigenvalues of an untwisted real rank-two system doubled. This is a local compatibility observation, not a constructed global VHS or a degeneration.

Those remaining cases require additional information about the new node spectra, parabolic degrees, or branch subgroups. No classification of arbitrary exterior crossing curves, and no bound on the full family, follows here.
