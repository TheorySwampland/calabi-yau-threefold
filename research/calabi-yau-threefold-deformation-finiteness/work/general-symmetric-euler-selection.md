# Symmetric differential selection in arbitrary rational rank

**Dependency correction (2026-10-27).** The [type-III Euler correction](general-type-iii-euler-correction.md) restricts the earlier positive-cube and two-flop arguments for a negative-Chern prime. Any conclusion in this note using that shortcut, or the resulting universal negative-prime nullity theorem, is conditional on the required Chern and cubic bounds along its actual program; arbitrary nonnormal terminal type III is not covered by the cited classification. Assertions proved without that dependency retain their stated scope. In particular, no universal bound of two or three null flops is currently justified by that route.

Date: 2026-10-23. Status: a new extension of the irrational Euler argument to arbitrary rational rank, using symmetric powers whose degree grows with the integral approximation parameter. The deductions remain subject to independent mathematical review. Canonical-target continuation and unrestricted deformation finiteness remain unresolved.

Subsequent update: [orbifold Euler selection](general-orbifold-euler-selection.md) extends the argument to isolated quotient canonical targets with a smooth strict crepant resolution. Its degree choice \(m\asymp t^{3/4}\) removes tangency from the pseudoeffective-span step, and the smooth pullback selects nef classes retaining every null-curve constraint. The orbifold Euler condition is automatic for a target with exactly one nontrivial quotient point; ample restriction remains required.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold. Let \(\alpha\) be nef of numerical dimension two, with \(c_2(X)\alpha=0\), and let \(W\) be its minimal rational linear envelope. Suppose

\[
\alpha^2W=0,\qquad c_3(X)\ne0.
\tag{1}
\]

**Theorem.** If \(\alpha\) restricts to an ample real class on some smooth ample divisor \(S\), then \(W\) is spanned by rational nef Chern-zero classes. Its restricted cubic is identically zero. In particular, \(X\) has a nonzero rational nef cubic-zero class, hence a fibration under the accepted semiampleness input.

There is no bound on \(\dim W\) in this statement. It strengthens [the preceding Euler criterion](general-irrational-euler-selection.md), whose use of one-forms and two-forms only gave a contradiction when the approximating cubes were zero.

The new point is uniform higher-cohomology vanishing for

\[
\operatorname{Sym}^{m_j}\Omega_X^1\otimes L_j,
\qquad
\operatorname{Sym}^{m_j}T_X\otimes L_j,
\qquad
m_j=\lfloor\sqrt{t_j}\rfloor,
\tag{2}
\]

where \(L_j=t_j\alpha+O(1)\) is integral. The symmetric-power Euler term grows cubically in \(m_j\) after division by the rank, whereas \(L_j^3=O(t_j)\). No quantitative Diophantine approximation beyond bounded-error lattice rounding is needed.

**Corollary.** Suppose \(c_2(X)\ne0\), \(c_3(X)\ne0\), and the nef Chern-zero face contains a numerical-dimension-two class \(\alpha\). Then either \(X\) has a nonzero rational nef cubic-zero class, or an \(\alpha\)-trivial crepant divisorial contraction is attained after at most three \(\alpha\)-trivial flops.

The target in the second alternative can be canonical rather than smooth. Its [retained curve constraints](general-canonical-face-descent.md) remain part of the continuation problem. Neither Euler zero nor Chern-zero square-zero classes are covered by the argument below.

## Vanishing with a growing symmetric power

The following lemma is independent of \(c_2\), \(c_3\), and rational-envelope hypotheses.

**Lemma.** Let \(X\) be a smooth projective threefold with \(K_X\simeq\mathcal O_X\). Let \(S\) be a smooth ample divisor, put \(H=[S]\), and let \(\alpha\) be nef with \(\alpha|_S\) ample. Suppose integral line-bundle classes satisfy

\[
L_j=t_j\alpha+\delta_j,\qquad t_j\longrightarrow+\infty,
\qquad \delta_j\in K
\tag{3}
\]

for a fixed compact set \(K\subset N^1(X)_{\mathbb R}\). If \(m_j\ge1\) are integers with \(m_j/t_j\to0\), then, for \(E=\Omega_X^1\) and for \(E=T_X\),

\[
H^i\!\left(X,\operatorname{Sym}^{m_j}E\otimes L_j\right)=0
\quad(i\ge2,\ j\gg0).
\tag{4}
\]

**Proof.** Use the quotient convention for \(\pi:\mathbb P(E)\to X\), so that \(\pi_*\mathcal O_{\mathbb P(E)}(m)=\operatorname{Sym}^mE\) for \(m\ge0\), with no higher direct images. Since \(E\) has rank three and trivial determinant,

\[
K_{\mathbb P(E)}=\mathcal O_{\mathbb P(E)}(-3).
\tag{5}
\]

Choose one positive integer \(a\), valid for both choices of \(E\), such that

\[
A_E=\mathcal O_{\mathbb P(E)}(1)\otimes\pi^*\mathcal O_X(aH)
\]

is ample. Choose a positive integer \(b\) such that \(bH+\delta\) is ample for every \(\delta\in K\). Thus \(L_j+bH\) is nef. Set

\[
g_j=a(m_j+3)+b.
\tag{6}
\]

The line bundle

\[
\begin{aligned}
&\mathcal O_{\mathbb P(E)}(m_j+3)
 \otimes\pi^*\!\left(L_j+g_jH\right)\\
&\hspace{12mm}=
A_E^{\otimes(m_j+3)}\otimes\pi^*(L_j+bH)
\end{aligned}
\]

is ample. Kodaira vanishing on the smooth projective bundle, followed by its direct-image formula, gives

\[
H^i\!\left(X,\operatorname{Sym}^{m_j}E\otimes(L_j+g_jH)\right)=0
\quad(i>0).
\tag{7}
\]

Now restrict the projective bundle to \(S\). Adjunction and \(\det(E|_S)\simeq\mathcal O_S\) give

\[
K_{\mathbb P(E|_S)}
=\mathcal O_{\mathbb P(E|_S)}(-3)\otimes\pi_S^*\mathcal O_S(H).
\tag{8}
\]

Because \(\alpha|_S\) is ample, the errors \(\delta_j|_S\) remain bounded, and \(m_j=o(t_j)\), the classes

\[
L_j|_S-a(m_j+3)H|_S
\tag{9}
\]

are ample for all sufficiently large \(j\). This assertion is uniform in the two fixed bundles \(E\). For example, choose \(\epsilon>0\) with \(\alpha|_S-\epsilon H|_S\) ample and absorb all bounded errors into a fixed multiple of \(H|_S\).

For every integer \(k\ge1\), the adjoint difference on \(\mathbb P(E|_S)\) for the target bundle
\(\mathcal O(m_j)\otimes\pi_S^*(L_j|_S+kH|_S)\) is

\[
\mathcal O(m_j+3)\otimes
\pi_S^*\!\left(L_j|_S+(k-1)H|_S\right).
\]

Writing this as \(A_E|_{\mathbb P(E|_S)}^{\otimes(m_j+3)}\) tensored with the pullback of (9) plus \((k-1)H|_S\) proves ampleness. Kodaira vanishing therefore gives

\[
H^i\!\left(S,\operatorname{Sym}^{m_j}(E|_S)
\otimes(L_j|_S+kH|_S)\right)=0
\quad(i>0,\ k\ge1).
\tag{10}
\]

The restriction of \(\operatorname{Sym}^{m_j}E\otimes(L_j+g_jH)\) to the thickened divisor \(g_jS\) has a finite filtration with precisely the layers in (10), for \(1\le k\le g_j\). All its positive-degree cohomology vanishes. Apply this and (7) to

\[
\begin{aligned}
0\longrightarrow &\operatorname{Sym}^{m_j}E\otimes L_j\\
\longrightarrow &\operatorname{Sym}^{m_j}E\otimes(L_j+g_jH)\\
\longrightarrow &
\left(\operatorname{Sym}^{m_j}E\otimes(L_j+g_jH)\right)|_{g_jS}
\longrightarrow0.
\end{aligned}
\]

The resulting long exact sequence proves (4). The thickness is allowed to grow linearly with \(m_j\); the positivity on \(S\) controls every layer simultaneously. \(\square\)

This is a new uniform version of the fixed-bundle hyperplane argument. The latter's published integer-ray inspiration is [Liu–Svaldi, Lemma 3.2 and Theorem 1.7](https://arxiv.org/html/2010.12233#S3); neither that result nor a fixed-bundle Fujita constant is silently used for the varying bundles in (2).

## Symmetric-power Euler characteristic

Put

\[
r_m=\binom{m+2}{2},\qquad
A_m=\frac{m(m+3)}{12},\qquad
B_m=\frac{m(m+3)(2m+3)}{120}.
\tag{11}
\]

For \(E=T_X\), the Chern character through degree three is

\[
\frac{\operatorname{ch}(\operatorname{Sym}^mE)}{r_m}
=1-A_m c_2(X)+B_m c_3(X).
\tag{12}
\]

For \(E=\Omega_X^1\), the last term has the opposite sign. In particular both bundles have numerically trivial first Chern class.

Here is an explicit calculation of the coefficients. For roots \(x_1+x_2+x_3=0\), the weights are \(a_1x_1+a_2x_2+a_3x_3\), where \(a_i\ge0\) and \(\sum a_i=m\). The symmetric quadratic and cubic expressions are multiples of \(c_2\) and \(c_3\), respectively. Evaluate at \((x_1,x_2,x_3)=(1,1,-2)\). The weight \(m-3c\) has multiplicity \(m-c+1\), and

\[
\begin{aligned}
\sum_{c=0}^m(m-c+1)(m-3c)^2
 &=\frac{m(m+1)(m+2)(m+3)}4,\\
\sum_{c=0}^m(m-c+1)(m-3c)^3
 &=-\frac{m(m+1)(m+2)(m+3)(2m+3)}{20}.
\end{aligned}
\tag{13}
\]

Division by \(2\) and \(6\), and then by \(c_2=-3\) and \(c_3=-2\), gives (12). These polynomial identities were also checked exactly by symbolic summation.

Since the Todd class is \(1+c_2(X)/12\), Riemann–Roch gives, whenever \(c_2(X)L=0\),

\[
\frac{\chi(X,\operatorname{Sym}^mT_X\otimes L)}{r_m}
=\frac{L^3}{6}+B_m c_3(X),
\qquad
\frac{\chi(X,\operatorname{Sym}^m\Omega_X^1\otimes L)}{r_m}
=\frac{L^3}{6}-B_m c_3(X).
\tag{14}
\]

## Rational pseudoeffective span

Let \(V\subset W\) be the rational linear span of all rational pseudoeffective classes in \(W\). Suppose for a contradiction that \(V\ne W\). Minimality of \(W\) implies \(\alpha\notin V\).

Choose integral classes by ordinary lattice rounding,

\[
L_j=t_j\alpha+\delta_j\in\Lambda_W,
\qquad t_j\to+\infty,\qquad \delta_j\in K,
\tag{15}
\]

with one fixed compact error set. For large \(j\), \(L_j\notin V\), and hence \(L_j\) is not pseudoeffective. Also \(c_2(X)L_j=0\), because the rational Chern functional vanishes on the minimal rational envelope of \(\alpha\).

No symmetric differential in (2) can have a section after twisting by \(L_j\). Indeed, if a nonzero section gives a saturated line subsheaf
\(\mathcal O_X(-L_j+B)\subset\operatorname{Sym}^mE\), with \(B\) effective, its torsion-free quotient has first Chern class \(L_j-B\). For \(E=\Omega_X^1\), this quotient is a quotient of a cotangent tensor power. The same holds for \(E=T_X\), since a trivialization of \(K_X\) identifies \(T_X\simeq\Omega_X^2\). The determinant is pseudoeffective by [Campana–Păun, Theorem 1.3](https://arxiv.org/pdf/1508.02456#page=3), and adding \(B\) would make \(L_j\) pseudoeffective. This is impossible.

Set \(m_j=\lfloor\sqrt{t_j}\rfloor\). The preceding vanishing lemma kills degrees at least two for both bundles, and degree zero has just been excluded. Their Euler characteristics are therefore nonpositive. Equations (14) imply

\[
L_j^3
\le-6B_{m_j}|c_3(X)|
=-\frac{m_j(m_j+3)(2m_j+3)}{20}|c_3(X)|.
\tag{16}
\]

On the other hand, (1) and boundedness of \(\delta_j\in W\) give

\[
L_j^3
=3t_j\alpha\delta_j^2+\delta_j^3
=O(t_j).
\tag{17}
\]

The right side of (16) has negative order \(t_j^{3/2}\), contradicting (17) and \(c_3(X)\ne0\). Thus

\[
\operatorname{span}_{\mathbb Q}
\bigl(W_{\mathbb Q}\cap\overline{\operatorname{Eff}}(X)\bigr)
=W_{\mathbb Q}.
\tag{18}
\]

The argument excludes every proper rational span at once. It does not merely produce one rational pseudoeffective direction, which would be insufficient in higher rank.

## From full span to a rational nef cone

For completeness, the [small-fixed-part selection mechanism](general-rank-two-null-selection.md#one-rational-pseudoeffective-direction) gives the required stronger conclusion from (18).

Let \(d=\dim W\ge2\). Choose \(d-1\) linearly independent rational pseudoeffective classes \(D_i\in W\). Their rational span does not contain \(\alpha\), so the bounded set

\[
U=\left\{a\alpha+\sum_{i=1}^{d-1}b_iD_i:
\frac12<a<\frac32,\quad\frac12<b_i<\frac32\right\}
\tag{19}
\]

is relatively open in \(W\). Its classes are pseudoeffective, and their divisorial Zariski negative parts are bounded coefficientwise on the fixed finite support of \(\sum_iN_\sigma(D_i)\).

Density of the positive flow \(t\alpha\) in \(W/\Lambda_W\) supplies integral classes
\(M_j=s_j\alpha+\epsilon_ju_j\), where \(s_j\to+\infty\), \(\epsilon_j\to0\), and \(u_j\in U\). Their negative coefficients tend to zero on that fixed support. The integral pseudoeffective small-fixed-part lemma makes all sufficiently large \(M_j\) nef.

Their real span is rational and contains the limit \(\alpha=\lim M_j/s_j\). Minimality of \(W\) therefore makes that span all of \(W\). This proves that \(W\) is spanned by rational nef Chern-zero classes. If \(d=1\), the original ray is already rational and this conclusion is immediate.

Finally, \(\alpha^2\) is a nonzero linear functional nonnegative on the pseudoeffective cone, so it is strictly positive on the big cone. Equation (1) makes \(W\) disjoint from that cone. Every nef class in \(W\) consequently has cube zero. A finite set of the \(M_j\) spanning \(W\) generates a relatively open nef cone; the cubic vanishes on that open set and hence identically on \(W\). Accepted semiampleness of any nonzero rational nef class selected above gives the claimed fibration.

## The unrestricted-rank nonzero-Euler alternative

If a negative-Chern prime exists, [the full-face contraction theorem](general-full-chern-face-selection.md#every-negative-chern-prime-is-null) already supplies an \(\alpha\)-trivial divisorial contraction after at most two null flops.

Otherwise \(c_2(X)\ne0\) and the same theorem gives \(\alpha^2=\kappa c_2(X)\), with \(\kappa>0\). This implies (1) for the minimal rational envelope \(W\).

If \(\alpha\)-null curves cover \(X\), [the proportional-square nef-reduction argument](general-proportional-square-selection.md) gives a rational nef cubic-zero class. If there is no covering family and no prime divisor \(E\) with \(\alpha|_E\equiv0\), [the ample-section lemma](general-irrational-euler-selection.md#when-a-general-ample-section-suffices) applies, and the theorem above gives that class.

For a fully null prime \(E\), proportionality gives \(c_2(X)E=0\). If \(E\) is nef, it cannot be big because the Chern hyperplane contains no big class, and it gives the fibration. If \(E\) is not nef, an \(E\)-negative curve lies inside \(E\) and is \(\alpha\)-null. The corresponding contraction is divisorial or small. In the small case, one \(\alpha\)-trivial flop makes \(E\) negative-Chern; at most two additional null flops then give the divisorial contraction. This is the same geometric endpoint argument as before, now without a bound on the rational rank.

The improvement removes the higher-rank Euler obstruction from the ample-restriction branch. It does not remove the canonical-target constraint, the possibility \(c_3(X)=0\), or the numerical-dimension-one residual. It supplies no primitive-volume bound.
